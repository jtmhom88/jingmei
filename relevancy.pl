#!/usr/bin/perl

use strict;
use DBI;
use DateTime;
use JSON;

# redirect STDERR to STDOUT
*STDERR = *STDOUT;


# Set Globals
#my $ipaddress = "172.31.27.121";
#my $host = "172.31.39.51";
my $host = $ENV{'MYSQL_IP'};
my $user = $ENV{'MYSQL_USER'};
my $anshobango = $ENV{'MYSQL_PWD'};
my $database = 'sentiment';

print "$host $user $database \n";   # never print the password: this goes to a cron log

# Get all the keywords
my $key_file = "./conf/keywords.txt";
open(my $fh, $key_file) || die "Cannot read $key_file\n";;
my @keywords;
# Read keywords.txt one line at a time and decide how strictly each
# keyword should match:
#
# 1. Line starts with "=" (e.g. "=ai") -> STRICT, whole word only.
#    The word after the "=" matches only when it stands on its own:
#    the characters just before and after it must not be letters or
#    digits. So "...-ai-stocks..." counts, but "again", "raises" and
#    "daily" do not.
#
# 2. Any other line (e.g. "bank") -> LOOSE, match anywhere, even inside
#    a longer word ("banking", "bankrupt"). This is how every keyword
#    worked before the "=" option existed.
#
# Each keyword is stored as a ready-made search pattern. \Q...\E makes
# Perl treat the word as literal text, not regex symbols (a safety
# measure; the keywords are plain words anyway).
while (my $row = <$fh>) {
  #print $row;
  chomp($row);
  if ($row =~ m/^\s*=(\w+)/) {
    # "=ai" -> whole word only (not inside "again", "raises", ...)
    push(@keywords, qr/(?<![a-z0-9])\Q$1\E(?![a-z0-9])/);
  } elsif ($row =~ m/(\w+)/) {
    #print "match $1\n";
    push(@keywords, qr/\Q$1\E/);
  };
};

my @crypto = ('bitcoin','blockchain','crypto','ethereum','litecoin','ripple','iota');
# my $teststring = "http://www.thestreet.com/story/13426926/1/vw-digs-itself-into-deeper-hole-over-diesel-emissions.html";
# $teststring = lc($teststring);
# print "Teststring: $teststring\n";

# foreach my $word (@keywords) {
#    if ($teststring =~ m/$word/) {
#      print "Found: $word $teststring\n";
#    }
# }
# die "OOPS";

# Connect to Mysql
my $dbh = DBI->connect(
    "dbi:mysql:dbname=$database;host=$host",
    "$user",
    "$anshobango",
    {RaiseError => 1, AutoCommit =>1, mysql_auto_reconnect=>1}
) or die $DBI::errstr;

# Get article urls
my $table = 'article_urls';

my $sql = "SELECT * from $database.$table where insert_date > DATE_SUB(NOW(), INTERVAL 4 DAY) ";

my $sth = $dbh->prepare($sql)
    || die "$DBI::errstr";
$sth->execute();

my %relevancy;
my %crypto_flag;
my $i=0;
# Print number of rows found
if ($sth->rows < 0) {
    die "Zero rows found.\n";
} else {
    # Loop if results found
    while (my $results = $sth->fetchrow_hashref) {
			my $idx = $results->{idx}; # get idx
			my $url = $results->{url}; # get the URL field
			$url = lc($url); # lowercase
			my $title = $results->{title}; # get the URL field
			#print "$idx $url $title\n";
			foreach my $word (@keywords) {
			  if ($url =~ /$word/) {
			    #print "Found: $word in $url\n";
			    $relevancy{$idx}++;
			    $crypto_flag{$idx}=0;
			    $i++;
			  }
			}
			foreach my $cw (@crypto) {
			  if ($url =~ /$cw/) {		
			    #print "Found: $cw in $url\n";
			    #$relevancy{$idx}=0;
			    $crypto_flag{$idx}++;
			  }
			}
    }
}
print "Found $i rows\n";
printf ">> Total %d rows\n", $sth->rows;

$i=0;
foreach my $key (keys %relevancy) {
	print "$key $relevancy{$key}\n";
	my $sql="UPDATE IGNORE $database.$table set relevancy_score=$relevancy{$key}, crypto_flag=$crypto_flag{$key} where idx=$key ";
	print "$sql\n";
	$dbh->do($sql) || die "$DBI::errstr";;
	$i++;
}
print "Total matched urls $i\n";

# Disconnect
$sth->finish;
$dbh->disconnect;

exit;

