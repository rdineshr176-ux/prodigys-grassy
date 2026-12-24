# Optional NS-2 TCP/UDP shared bottleneck sample for Experiment 07.
set ns [new Simulator]
set tf [open perf.tr w]
$ns trace-all $tf
proc finish {} { global ns tf; $ns flush-trace; close $tf; exit 0 }
set n0 [$ns node]
set n1 [$ns node]
set n2 [$ns node]
set n3 [$ns node]
$ns duplex-link $n0 $n2 2Mb 10ms DropTail
$ns duplex-link $n1 $n2 2Mb 10ms DropTail
$ns duplex-link $n2 $n3 1Mb 20ms DropTail
$ns queue-limit $n2 $n3 10
set tcp [new Agent/TCP]
set tsink [new Agent/TCPSink]
$ns attach-agent $n0 $tcp
$ns attach-agent $n3 $tsink
$ns connect $tcp $tsink
$tcp set fid_ 1
set ftp [new Application/FTP]
$ftp attach-agent $tcp
set udp [new Agent/UDP]
set null [new Agent/Null]
$ns attach-agent $n1 $udp
$ns attach-agent $n3 $null
$ns connect $udp $null
$udp set fid_ 2
set cbr [new Application/Traffic/CBR]
$cbr attach-agent $udp
$cbr set packetSize_ 500
$cbr set rate_ 0.8Mb
$ns at 0.5 {$ftp start}
$ns at 0.5 {$cbr start}
$ns at 9.5 {$ftp stop}
$ns at 9.5 {$cbr stop}
$ns at 10.0 finish
$ns run
