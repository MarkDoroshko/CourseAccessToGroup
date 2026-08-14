from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "users" DROP COLUMN "phone_number";"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "users" ADD "phone_number" VARCHAR(255);"""


MODELS_STATE = (
    "eJztWFFv2jAQ/isoT63UVTRAYXsLlLasLUwl26pOk2USE6ImNk2ctajjv882MU5CwqBqJ2"
    "C8Jd/dxefvYvs7v2g+sZEXHndsBLVPpRcNQx+xhxR+VNLgeKxQDlA48ISjyzwEAgchDaBF"
    "GTiEXogYZKPQCtwxdQlmKI48j4PEYo4udhQUYfcxQoASB9ERCpjhx08Gu9hGzyiUr+MHMH"
    "SRZ6fydG0+tsABnYwF1sH0XDjy0QbAIl7kY+U8ntARwXNvF1OOOgijAFLEP0+DiKfPs4un"
    "KWc0y1S5zFJMxNhoCCOPJqY7AArTAOj2TNBvmwBoaxBkEczJZamGYvYOT+GDflKtVxuV02"
    "qDuYg050h9OhtaETMLFPR0TW0q7JDCmYfgWJFqBYgzASBdJPeMWajro3yG05EZpu049Fg+"
    "ZHmXLC8jXgKKefW3/Qvq2QTtHvYmccmX8Gx2btp907j5wofzw/DRE/wZZptbdIFOMujB6S"
    "HHCVtIs+U1/0jpe8e8LPHX0n2v2xb0kpA6gRhR+Zn3Gs8JRpQATJ4AtBN/p0Qla8xTVT0a"
    "26+sejpyX/VNqbrkKFH2OHtVdYqec+ptMjS/1tI/U2XG1hbWdVkd23dmqoTdb8Zt69K4Pb"
    "gx7g5TZbzudS+ku6pht3Xda4qNVpHNCjEiwSLdrREM8ulWETtBuObDZ+Ah7NARe62UlxRA"
    "0l0pZxaHLIQuTGmCxflDArCWLEgH/V0ebAPPb6AQuOYaPhQLhLwf+ZwEyHXwFZoIqjssKY"
    "gtlMNrLDC/hmgb/+Op/Ickqs7YAD7NdWrm12LTZ5NGdLbmjX7LOGtrgucBtB6eYGCDFOHc"
    "QnSSQea+iyZf97MIxNAR/PCJ8LSTxOcoflmQYsUfMY+94t8r/r3i32Ttt1f8/2PVV1P8Hn"
    "IC6OeKpKbrFG6mmcC3EUqbsK1+1PVKpa6XK6eNWrVerzXK8/110bRso212Lvhem6qs3HwT"
    "y44doOJ5jT4gGfOqTiCmdWPWV6oR0Gu1FToB5lXYCghbmuYhGxisy3MqaE90IdELzUGxik"
    "1Kt/iuOLPnxGHnV7fIg2KChf2CvJDesuOkqF+YvqfEN1DgWiMtR+THlqUyHyqfvc7fFZ3/"
    "i7Vu8fpadUdMhOzgFdS7nDx8Ua3BcOy+g+yelFe54WNehewKW+aOj2CKcE7L8rnf6xY0qS"
    "ok26u4Fi39LnluuI3XfEvI5WQsv7/OXlUfpTsN/oHmeif92x9m0z+5N8K5"
)
