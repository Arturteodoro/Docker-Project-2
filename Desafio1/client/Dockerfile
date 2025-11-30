FROM alpine:latest

RUN apk add --no-cache curl bash

WORKDIR /app
COPY run.sh .

CMD ["bash", "run.sh"]