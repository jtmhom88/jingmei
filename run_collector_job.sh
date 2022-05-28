#!/bin/bash
set -x
DATE=`date +%Y-%m-%d:%H:%M:%S`
echo $DATE
echo "Begin..."
source /home/jupyter/.bashrc
pushd /home/jupyter/jingmei/
conda activate py27env
python collector.py
sleep 5 
python zero_hedge.py
sleep 5 
python retry_articles.py
sleep 5 
perl relevancy.pl
DATE=`date +%Y-%m-%d:%H:%M:%S`
echo $DATE
echo "Done!"
exit
