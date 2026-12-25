#!/bin/bash
s=$(date +%s.%N); out=$(/tmp/rev540/mine/cov $1 $2 $3); e=$(date +%s.%N); echo "$out t=$(echo "$e-$s"|bc)"
