import CoreImage
import Vision

// vision subject|sheet in.png out.png: Apple's on-device subject lifting and paper-sheet detection,
// the two steps the app takes before it converts. Exit 2: nothing found, use the whole photo.
let args = CommandLine.arguments
let mode = args[1], input = URL(fileURLWithPath: args[2]), output = URL(fileURLWithPath: args[3])
let source = CIImage(contentsOf: input, options: [.applyOrientationProperty: true])!
let handler = VNImageRequestHandler(ciImage: source, options: [:])
let result: CIImage
if mode == "subject" {
    let request = VNGenerateForegroundInstanceMaskRequest()
    try handler.perform([request])
    guard let found = request.results?.first, !found.allInstances.isEmpty else { exit(2) }
    let buffer = try found.generateMaskedImage(ofInstances: found.allInstances, from: handler,
                                               croppedToInstancesExtent: false)
    result = CIImage(cvPixelBuffer: buffer)
} else {
    let request = VNDetectDocumentSegmentationRequest()
    try handler.perform([request])
    guard let quad = request.results?.first, quad.confidence >= 0.9 else { exit(2) }
    let size = source.extent.size
    func point(_ p: CGPoint) -> CIVector { CIVector(x: p.x * size.width, y: p.y * size.height) }
    result = source.applyingFilter("CIPerspectiveCorrection", parameters: [
        "inputTopLeft": point(quad.topLeft), "inputTopRight": point(quad.topRight),
        "inputBottomLeft": point(quad.bottomLeft), "inputBottomRight": point(quad.bottomRight)])
}
try CIContext().writePNGRepresentation(of: result, to: output, format: .RGBA8,
                                       colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
