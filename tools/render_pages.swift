// Render PDF pages to PNG so a page can be inspected visually (tables, match lists).
// Usage: swift tools/render_pages.swift <input.pdf> <outDir> <firstPage> [lastPage] [scale]
import Foundation
import PDFKit
import AppKit

let a = CommandLine.arguments
guard a.count >= 4, let doc = PDFDocument(url: URL(fileURLWithPath: a[1])) else {
    FileHandle.standardError.write("usage: render_pages.swift in.pdf outDir first [last] [scale]\n".data(using: .utf8)!); exit(1)
}
let outDir = a[2], first = max(1, Int(a[3]) ?? 1)
let last = a.count > 4 ? min(doc.pageCount, Int(a[4]) ?? first) : first
let scale = CGFloat(a.count > 5 ? Double(a[5]) ?? 1.6 : 1.6)
try? FileManager.default.createDirectory(atPath: outDir, withIntermediateDirectories: true)
for i in (first - 1)..<last {
    guard let page = doc.page(at: i) else { continue }
    let box = page.bounds(for: .mediaBox)
    let w = Int(box.width * scale), h = Int(box.height * scale)
    guard let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                              space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue) else { continue }
    ctx.setFillColor(CGColor(gray: 1, alpha: 1)); ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    guard let img = ctx.makeImage() else { continue }
    let rep = NSBitmapImageRep(cgImage: img)
    let path = "\(outDir)/page-\(String(format: "%03d", i + 1)).png"
    try? rep.representation(using: .png, properties: [:])?.write(to: URL(fileURLWithPath: path))
    print(path)
}
