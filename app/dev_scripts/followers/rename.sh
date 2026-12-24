#!/bin/bash
lalala1="app/graphics/object_events/pics/pokemon/"
lalala2="a2"
for file in app/graphics/object_events/pics/pokemon/*.png; do
    name=${file##*/}
    base=${name%.png}
    #echo "${file}"
    #echo "${base}"
    echo "app/graphics/pokemon/${base}/follower.png"
    mv -- "$file" "app/graphics/pokemon/${base}/follower.png"
done
