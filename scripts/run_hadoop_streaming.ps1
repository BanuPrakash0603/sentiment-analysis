# Edit HADOOP_STREAMING_JAR and HDFS paths for your installation.
$ErrorActionPreference = "Stop"
$jar = $env:HADOOP_STREAMING_JAR
if (-not $jar) { throw "Set HADOOP_STREAMING_JAR to the full path of hadoop-streaming-*.jar" }
hdfs dfs -mkdir -p /social-sentiment/input
hdfs dfs -put -f data/processed/tweets.tsv /social-sentiment/input/
hadoop jar $jar `
  -input /social-sentiment/input/tweets.tsv `
  -output /social-sentiment/output `
  -mapper "python mapper.py" `
  -reducer "python reducer.py" `
  -file src/mapper.py -file src/reducer.py
