BEGIN { tcp=0; udp=0; tdrop=0; udrop=0 }
{
 if ($1=="r" && $4==3 && $5=="tcp") tcp+=$6
 if ($1=="r" && $4==3 && $5=="cbr") udp+=$6
 if ($1=="d" && $5=="tcp") tdrop++
 if ($1=="d" && $5=="cbr") udrop++
}
END {
 printf("TCP throughput : %.1f kbps\n",tcp*8/9.0/1000)
 printf("UDP throughput : %.1f kbps\n",udp*8/9.0/1000)
 printf("TCP drops      : %d\n",tdrop)
 printf("UDP drops      : %d\n",udrop)
}
