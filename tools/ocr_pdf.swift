// OCR a scanned PDF with Apple's Vision framework (on-device).
// Usage: swift tools/ocr_pdf.swift <input.pdf> <output.txt> [firstPage] [lastPage]
// Writes "=== PAGE n ===" markers followed by recognised lines (top-to-bottom).
import Foundation
import PDFKit
import Vision
import AppKit

let args = CommandLine.arguments
guard args.count >= 3, let doc = PDFDocument(url: URL(fileURLWithPath: args[1])) else {
    FileHandle.standardError.write("usage: ocr_pdf.swift in.pdf out.txt [first] [last]\n".data(using: .utf8)!); exit(1)
}
let first = args.count > 3 ? max(1, Int(args[3]) ?? 1) : 1
let last = args.count > 4 ? min(doc.pageCount, Int(args[4]) ?? doc.pageCount) : doc.pageCount
var out = ""

for i in (first - 1)..<last {
    guard let page = doc.page(at: i) else { continue }
    let box = page.bounds(for: .mediaBox)
    let scale: CGFloat = 2.5
    let w = Int(box.width * scale), h = Int(box.height * scale)
    guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                              space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { continue }
    ctx.setFillColor(CGColor(gray: 1, alpha: 1)); ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    guard let img = ctx.makeImage() else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    req.recognitionLanguages = ["en-US"]
    try? VNImageRequestHandler(cgImage: img, options: [:]).perform([req])
    let obs = (req.results ?? []).sorted { a, b in
        let ay = a.boundingBox.midY, by = b.boundingBox.midY
        if abs(ay - by) > 0.008 { return ay > by }
        return a.boundingBox.minX < b.boundingBox.minX
    }
    out += "=== PAGE \(i + 1) ===\n"
    for o in obs { if let t = o.topCandidates(1).first?.string { out += t + "\n" } }
}
try out.write(toFile: args[2], atomically: true, encoding: .utf8)
print("ok pages \(first)-\(last) of \(doc.pageCount)")
