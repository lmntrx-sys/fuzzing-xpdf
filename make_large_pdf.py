import struct

def make_pdf(output_path):
    parts = []

    # Header
    header = b"%PDF-1.4\n"
    parts.append(header)

    # We need at minimum:
    # obj 1: Catalog (/Root)
    # obj 2: Pages
    # obj 3: Page
    # obj 4: Content stream (the one with the broken endstream)
    
    offsets = {}   # object number -> byte offset

    # Object 1: Catalog
    offsets[1] = sum(len(p) for p in parts)
    parts.append(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")

    # Object 2: Pages
    offsets[2] = sum(len(p) for p in parts)
    parts.append(b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n")

    # Object 3: Page
    offsets[3] = sum(len(p) for p in parts)
    parts.append(
        b"3 0 obj\n"
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] "
        b"/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>\n"
        b"endobj\n"
    )

    # Object 4: Content stream — set /Length near UINT_MAX
    content = b"BT /F1 24 Tf 20 100 Td (Hello World) Tj ET"
    stream_length = 4294967290                     # Value near 32-bit UINT_MAX (4294967295)
    
    offsets[4] = sum(len(p) for p in parts)
    parts.append(
        b"4 0 obj\n"
        b"<< /Length " + str(stream_length).encode() + b" >>\n"
        b"stream\n" +
        content + b"\n"
        b"Xndstream\n"
        b"endobj\n"
    )

    # Object 5: Font (minimal, so the page resource lookup doesn't abort)
    offsets[5] = sum(len(p) for p in parts)
    parts.append(
        b"5 0 obj\n"
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\n"
        b"endobj\n"
    )

    # xref table — offsets computed from actual byte positions above
    xref_offset = sum(len(p) for p in parts)
    num_objects = 6   # 0 through 5

    xref = b"xref\n"
    xref += b"0 %d\n" % num_objects
    xref += b"0000000000 65535 f \n"   # object 0: always free-list head
    for i in range(1, num_objects):
        xref += b"%010d 00000 n \n" % offsets[i]

    parts.append(xref)

    # Trailer
    parts.append(
        b"trailer\n"
        b"<< /Size %d /Root 1 0 R >>\n" % num_objects +
        b"startxref\n" +
        str(xref_offset).encode() + b"\n"
        b"%%EOF\n"
    )

    with open(output_path, "wb") as f:
        for p in parts:
            f.write(p)

    print(f"Written to {output_path}")
    print(f"Object 4 (content stream) at offset: {offsets[4]}")
    print(f"xref table at offset: {xref_offset}")

make_pdf("large_broken_endstream.pdf")
