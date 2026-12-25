import AppKit
import CoreText

let input = CommandLine.arguments[1]
let output = CommandLine.arguments[2]
let page = CGRect(x: 0, y: 0, width: 595.28, height: 841.89)
let navy = NSColor(calibratedRed: 0.055, green: 0.15, blue: 0.27, alpha: 1)
let teal = NSColor(calibratedRed: 0.02, green: 0.49, blue: 0.51, alpha: 1)
let blue = NSColor(calibratedRed: 0.12, green: 0.36, blue: 0.62, alpha: 1)
let gray = NSColor(calibratedWhite: 0.30, alpha: 1)

func font(_ name: String, _ size: CGFloat) -> NSFont { NSFont(name: name, size: size) ?? NSFont.systemFont(ofSize: size) }
func clean(_ s: String) -> String {
    var x = s.replacingOccurrences(of: "**", with: "").replacingOccurrences(of: "`", with: "")
    x = x.replacingOccurrences(of: "[([^]]+)]\\(([^)]+)\\)", with: "$1 — $2", options: .regularExpression)
    x = x.replacingOccurrences(of: "^#{1,6}\\s*", with: "", options: .regularExpression)
    x = x.replacingOccurrences(of: "^[-*]\\s+", with: "•  ", options: .regularExpression)
    x = x.replacingOccurrences(of: "^>\\s*", with: "Catatan  ", options: .regularExpression)
    return x
}

let source = try String(contentsOfFile: input, encoding: .utf8)
let body = NSMutableAttributedString(string: "")
var inCode = false
for raw in source.components(separatedBy: .newlines) {
    if raw.trimmingCharacters(in: .whitespaces).hasPrefix("```") { inCode.toggle(); continue }
    if raw.isEmpty { body.append(NSAttributedString(string: "\n")); continue }
    if raw.hasPrefix("|---") || raw.hasPrefix("| :") { continue }
    let isTitle = raw.hasPrefix("# ")
    let isH2 = raw.hasPrefix("## ")
    let isH3 = raw.hasPrefix("### ")
    let text = clean(raw)
    let f: NSFont = inCode ? font("Menlo", 8) : (isTitle ? font("Helvetica-Bold", 18) : (isH2 ? font("Helvetica-Bold", 13.5) : (isH3 ? font("Helvetica-Bold", 10.5) : font("Helvetica", 9.1))))
    let color = inCode ? navy : ((isTitle || isH2) ? navy : (isH3 ? teal : gray))
    let p = NSMutableParagraphStyle()
    p.lineSpacing = inCode ? 1 : 3
    p.paragraphSpacing = isTitle ? 9 : (isH2 ? 7 : (isH3 ? 4 : 3))
    if inCode { p.firstLineHeadIndent = 7; p.headIndent = 7; p.tailIndent = -6 }
    let attrs: [NSAttributedString.Key: Any] = [.font: f, .foregroundColor: color, .paragraphStyle: p]
    body.append(NSAttributedString(string: text + "\n", attributes: attrs))
}

let url = URL(fileURLWithPath: output) as CFURL
var media = page
guard let ctx = CGContext(url, mediaBox: &media, nil) else { fatalError("Tidak dapat membuat PDF") }
ctx.beginPDFPage(nil)
ctx.setFillColor(navy.cgColor); ctx.fill(CGRect(x: 0, y: 0, width: page.width, height: page.height))
ctx.setFillColor(teal.cgColor); ctx.fill(CGRect(x: 0, y: 0, width: 13, height: page.height))
func draw(_ text: String, x: CGFloat, y: CGFloat, size: CGFloat, color: NSColor, face: String = "Helvetica") {
    let a = NSAttributedString(string: text, attributes: [.font: font(face, size), .foregroundColor: color])
    let line = CTLineCreateWithAttributedString(a)
    ctx.textPosition = CGPoint(x: x, y: y); CTLineDraw(line, ctx)
}
draw("AI ENGINEERING", x: 58, y: 655, size: 15, color: NSColor(calibratedRed: 0.35, green: 0.83, blue: 0.81, alpha: 1), face: "Helvetica-Bold")
draw("PANDUAN LENGKAP", x: 58, y: 594, size: 29, color: .white, face: "Helvetica-Bold")
draw("Membangun AI Chatbot dengan Python", x: 58, y: 552, size: 17, color: .white)
ctx.setFillColor(NSColor(calibratedRed: 0.08, green: 0.24, blue: 0.39, alpha: 1).cgColor)
ctx.fill(CGRect(x: 58, y: 328, width: 475, height: 132))
draw("DARI DASAR HINGGA ADVANCED", x: 78, y: 420, size: 12, color: .white, face: "Helvetica-Bold")
draw("28 bab  •  roadmap 24 minggu  •  proyek TAQ AI", x: 78, y: 388, size: 11, color: .white)
draw("Python 3.12  |  Edisi 1  |  Desember 2026", x: 58, y: 105, size: 10, color: NSColor(calibratedWhite: 0.83, alpha: 1))
ctx.endPDFPage()

let setter = CTFramesetterCreateWithAttributedString(body)
var location = 0
var pageNo = 1
while location < body.length {
    ctx.beginPDFPage(nil)
    let frameRect = CGRect(x: 48, y: 48, width: page.width - 96, height: page.height - 105)
    let path = CGPath(rect: frameRect, transform: nil)
    let frame = CTFramesetterCreateFrame(setter, CFRange(location: location, length: 0), path, nil)
    ctx.saveGState(); ctx.textMatrix = .identity
    CTFrameDraw(frame, ctx); ctx.restoreGState()
    let visible = CTFrameGetVisibleStringRange(frame)
    if visible.length == 0 { ctx.endPDFPage(); break }
    ctx.setFillColor(navy.cgColor); ctx.fill(CGRect(x: 0, y: page.height - 31, width: page.width, height: 31))
    draw("AI ENGINEERING  ·  PANDUAN CHATBOT PYTHON", x: 48, y: page.height - 21, size: 7.5, color: .white, face: "Helvetica-Bold")
    ctx.setStrokeColor(NSColor(calibratedWhite: 0.82, alpha: 1).cgColor)
    ctx.move(to: CGPoint(x: 48, y: 34)); ctx.addLine(to: CGPoint(x: page.width - 48, y: 34)); ctx.strokePath()
    draw("Modul pembelajaran  ·  Python 3.12", x: 48, y: 20, size: 7, color: gray)
    draw("\(pageNo)", x: page.width - 60, y: 20, size: 8, color: teal, face: "Helvetica-Bold")
    ctx.endPDFPage()
    location += visible.length; pageNo += 1
}
ctx.closePDF()
print("PDF dibuat: \(output) (\(pageNo) halaman termasuk sampul)")
