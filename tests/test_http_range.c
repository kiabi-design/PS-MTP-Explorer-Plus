#include "psmtp/http_range.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

static psmtp_http_request parse(const char *request, uint64_t size) {
    psmtp_http_request r;
    assert(psmtp_http_parse(request, strlen(request), "/file", size, &r) == 0);
    return r;
}
int main(void) {
    psmtp_http_request r;
    char response[512];
    r = parse("GET /file HTTP/1.1\r\nHost: localhost\r\nRange: bytes=0-1048575\r\n\r\n", 2097152);
    assert(r.status == 206 && r.offset == 0 && r.length == 1048576 && r.total == 2097152);
    assert(psmtp_http_response(response, sizeof(response), &r) > 0);
    assert(strstr(response, "206 Partial Content") && strstr(response, "Content-Range: bytes 0-1048575/2097152"));
    r = parse("GET /file HTTP/1.1\r\nHost: localhost\r\nRange: bytes=1048576-\r\n\r\n", 2097152);
    assert(r.status == 206 && r.offset == 1048576 && r.length == 1048576);
    r = parse("GET /file HTTP/1.1\r\nHost: localhost\r\nRange: bytes=2097152-2097153\r\n\r\n", 2097152);
    assert(r.status == 416 && r.length == 0);
    r = parse("GET /file HTTP/1.1\r\nHost: localhost\r\nRange: bytes=0-1,4-5\r\n\r\n", 2097152);
    assert(r.status == 200 && r.length == 2097152);
    r = parse("GET /file HTTP/1.1\r\nHost: localhost\r\nRange: bytes=0-1\r\nIf-Range: \"etag\"\r\n\r\n", 2097152);
    assert(r.status == 200 && r.offset == 0 && r.length == 2097152);
    r = parse("HEAD /file HTTP/1.1\r\nHost: localhost\r\nRange: bytes=0-1\r\n\r\n", 2097152);
    assert(r.status == 200 && r.head);
    puts("HTTP range parser: 6 cases passed");
    return 0;
}
