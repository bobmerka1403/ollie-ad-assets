#!/bin/bash
# alles.sh : bouwt alle acht na elkaar en ruimt de renderframes per video op
R=/home/claude/ollie-ad-assets/video/namaak/landen/IN/tools/render.sh
$R 3; rm -rf /tmp/gen/IN/r3
$R 5; rm -rf /tmp/gen/IN/r5
$R 1; rm -rf /tmp/gen/IN/r1
$R 2; rm -rf /tmp/gen/IN/r2
$R 4; rm -rf /tmp/gen/IN/r4
$R 6; rm -rf /tmp/gen/IN/r6
$R 7; rm -rf /tmp/gen/IN/r7
$R 8; rm -rf /tmp/gen/IN/r8
echo KLAAR
