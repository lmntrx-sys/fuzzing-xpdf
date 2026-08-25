# Test kludge buffer

object = []
content = b"BT /F1 24 Tf 20 100 Td (Hello World) Tj ET"
object.append(b"4 0 obj\n<< /Length %d >>\nstream\n%s\nXndstream\nendobj\n"
               % (len(content), content))
body = b"%PDF-1.4\n"
offsets = [0]  # object 0 is always the free-list head
for obj in object:
    offsets.append(len(body))
    body += obj

xref_offset = len(body)
xref = b"xref\n0 %d\n0000000000 65535 f \n" % (len(object) + 1)
for off in offsets[1:]:
    xref += b"%010d 00000 n \n" % off

trailer = (b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF"
           % (len(object) + 1, xref_offset))

with open("hello.pdf", "wb") as f:
    f.write(body + xref + trailer)
