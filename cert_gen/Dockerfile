FROM alpine:latest

RUN apk add --no-cache openssl

COPY generate.sh /generate.sh
RUN chmod +x /generate.sh

CMD ["/generate.sh"]
