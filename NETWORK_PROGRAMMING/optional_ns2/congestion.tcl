# Optional NS-2 sample for Experiment 06.
set ns [new Simulator]
set nf [open out.nam w]
$ns namtrace-all $nf
set tf [open out.tr w]
$ns trace-all $tf
set cw [open cwnd.tr w]
proc finish {} {
 global ns nf tf cw
 $ns flush-trace
 close $nf
 close $tf
 close $cw
 exit 0
}
set n0 [$ns node]
set n1 [$ns node]
set n2 [$ns node]
set n3 [$ns node]
$ns duplex-link $n0 $n2 2Mb 10ms DropTail
$ns duplex-link $n1 $n2 2Mb 10ms DropTail
$ns duplex-link $n2 $n3 1Mb 20ms DropTail
$ns queue-limit $n2 $n3 10
set tcp [new Agent/TCP/Reno]
set sink [new Agent/TCPSink]
$ns attach-agent $n0 $tcp
$ns attach-agent $n3 $sink
$ns connect $tcp $sink
set ftp [new Application/FTP]
$ftp attach-agent $tcp
proc plotWindow {src file} {
 global ns
 set now [$ns now]
 set w [$src set cwnd_]
 puts $file [list $now $w]
 $ns at [expr $now + 0.1] [list plotWindow $src $file]
}
$ns at 0.0 [list plotWindow $tcp $cw]
$ns at 0.1 {$ftp start}
$ns at 19.5 {$ftp stop}
$ns at 20.0 finish
$ns run
