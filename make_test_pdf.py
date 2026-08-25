# make_test_pdf.py
objects = []
objects.append(b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n")
objects.append(b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n")
objects.append(b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 200 200] "
               b"/Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>\nendobj\n")

content = b"BT /F1 24 Tf 20 100 Td (Hello World) Tj ET"
objects.append(b"4 0 obj\n<< /Length %d >>\nstream\n%s\nendstream\nendobj\n"
               % (len(content), content))
objects.append(b"5 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n")

body = b"%PDF-1.4\n"
offsets = [0]  # object 0 is always the free-list head
for obj in objects:
    offsets.append(len(body))
    body += obj

xref_offset = len(body)
xref = b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
for off in offsets[1:]:
    xref += b"%010d 00000 n \n" % off

trailer = (b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF"
           % (len(objects) + 1, xref_offset))

with open("hello.pdf", "wb") as f:
    f.write(body + xref + trailer)
