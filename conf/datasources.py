#!/usr/bin/python
import re

#Data source config format:

#"urls": list of dictionaries that each represent a URL to scan for links.
#In each dictionary, "url" is the actual URL to scan.  Then we scan each <a> tag in the HTML to 
#see if the href matches any of the regexes in "patterns".  If it does, append 
#"baseurl" to get a full article URL.

#"code": name we use for the data source

#"need-cookies": indicates whether the URL needs cookies to open.  (Just the front page URL, not the actual articles)
#So far, only Barron's needs cookies

datasources = {
    "wsj" : { 
	    "urls" : [
	     {"url" : "http://www.wsj.com", 
	     "patterns" : ['.*\/articles\/.*']},
	     {"url" : "http://www.wsj.com/news/markets",
	     "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/public/page/news-stock-market-movers.html",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/technology",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/business",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/economy",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/politics",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/us",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/world",
             "patterns" : ['.*\/articles\/.*']}
	     ],
	    "code" : "wsj",
	    "need-cookies" : "no",
	    "article-text-tag" : {"name" : "div", "class" : "article-wrap"},
	    "article-title-tag" : {"class_" : "wsj-article-headline"}
    },
    "wsj2" : { 
	    "urls" : [
	     {"url" : "http://www.wsj.com", 
	     "patterns" : ['.*\/articles\/.*']},
	     {"url" : "http://www.wsj.com/news/markets",
	     "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/public/page/news-stock-market-movers.html",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/technology",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/business",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/economy",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/politics",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/us",
             "patterns" : ['.*\/articles\/.*']},
             {"url" : "http://www.wsj.com/news/world",
             "patterns" : ['.*\/articles\/.*']}
	     ],
	    "code" : "wsj",
	    "need-cookies" : "no",
	    "article-text-tag" : {"name" : "article", "class" : re.compile(".*ArticleBodyContainer.*")},
	    "article-title-tag" : {"class_" : "wsj-article-headline"}
    },
    "moneybeat" : {
             "urls" : [
             {"url" : "http://blogs.wsj.com/moneybeat/",
             #actual article links have a date string in them, so should have 4 consecutive digits
             #We also don't want any comment links
             "patterns" : ['.*blogs.*\d{4}.*']}
             ],
             "code" : "moneybeat",
             "need-cookies" : "no",
             "article-text-tag" : {"name" : "div", "itemprop" : "articleBody"},
             "article-title-tag" : {"class_" : "wsj-article-headline"}
    },
    "yahoo" : { 
            "urls" : [
             {"url" : "http://finance.yahoo.com", 
             "patterns" : ['\/news\/.*']}
             ],
            "code" : "yahoo",
            "need-cookies" : "no",
            "article-text-tag" : {"name" : "div", "class_" : re.compile(".*canvas-body.*")},
            "article-title-tag" : {"class_" : "headline"}
    },
    "bloomberg" : {
	     "urls" : [
	     {"url" : "http://www.bloomberg.com/businessweek",
	     "patterns" : ['.*articles.*']},
	     {"url" : "http://www.bloomberg.com/markets",
	     "patterns" : ['.*articles.*']},
          {"url" : "http://www.bloomberg.com",
             "patterns" : ['.*articles.*']}
	     ],
	     "code" : "bloomberg",
	     "need-cookies" : "no",
	     "article-text-tag" : {"name" : "div", "class_" : "body-copy-v2"},
	     "article-title-tag" : {}
    },
    "seekingalpha" : {
	     "urls" : [
	     {"url" : "http://www.seekingalpha.com",
	     "patterns" : ['.*\/article\/.*']},
	     {"url" : "http://www.seekingalpha.com/market-outlook",
	     "patterns" : ['.*\/article\/.*']},
	     {"url" : "http://www.seekingalpha.com/market-outlook/todays-market",
	     "patterns" : ['.*\/article\/.*']}	     
	     ],
	     "code" : "seekingalpha",
	     "need-cookies" : "no",
	     #Login needed to see full articles!
             "article-text-tag" : {"name" : "div", "class_" : re.compile(".*sa-art.*")},
	     "article-title-tag" : {}
    },
    "newsmax" : {
             "urls" : [
             {"url" : "http://www.newsmax.com/finance",
             #actual article links have a 6-digit ID code
             "patterns" : ['.*\d{6}']},
             {"url" : "http://www.newsmax.com/economy",
             #actual article links have a 6-digit ID code
             "patterns" : ['.*\d{6}']},
             {"url" : "http://www.newsmax.com/markets",
             #actual article links have a 6-digit ID code
             "patterns" : ['.*\d{6}']},
             {"url" : "http://www.newsmax.com/insiders",
             #actual article links have a 6-digit ID code
             "patterns" : ['.*\d{6}']},
             {"url" : "http://www.newsmax.com/money-wire",
             #actual article links have a 6-digit ID code
             "patterns" : ['.*\d{6}']},
             {"url" : "http://www.newsmax.com/companies",
             #actual article links have a 6-digit ID code
             "patterns" : ['.*\d{6}']},             
             {"url" : "http://www.newsmax.com/investing--analysis",
             #actual article links have a 6-digit ID code
             "patterns" : ['.*\d{6}']}
             ],
             "code" : "newsmax",
             "need-cookies" : "no",
             "article-title-tag" : {"itemprop" : "headline"},
             "article-text-tag" : {"name" : "div", "id" : "mainArticleDiv"}
    }, 
    "cnbc" : {
	     "urls" : [
	     {"url" : "http://www.cnbc.com/",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=1",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=2",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=3",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=4",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=5",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=6",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=7",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-top-news-and-analysis/?page=8",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "https://www.cnbc.com/commentary/?page=1",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "https://www.cnbc.com/finance/?page=1",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "https://www.cnbc.com/earnings/?page=1",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "https://www.cnbc.com/europe-news/?page=1",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "https://www.cnbc.com/asia-news/?page=1",
	     #actual article links contain a date
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/markets",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/trading-nation",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/trader-talk",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/mad-money",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/market-insider",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/finance",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/wall-street",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/economy",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/world-economy",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-economy",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/world-markets",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/us-markets",
	     "patterns" : ['.*\/\d{4}\/.*']},
             {"url" : "http://www.cnbc.com/central-banks",
         ##
	     #actual article links contain a date
	     "patterns" : ['\/\d{4}.*']}
	     ],
	     "code" : "cnbc",
	     "need-cookies" : "no",
	     "article-title-tag" : {"class_" : "title"},
	     "article-text-tag" : {"name" : "div", "class_" : "ArticleBody-articleBody"}
    },
     "barrons" : {
	     "urls" : [
	     {"url" : "http://www.barrons.com",
	     #Articles require a subscription
	     #Can still get blog links w/out subscription
	     "patterns" : ['.*blogs.*\d{4}.*','.*articles.*']}
	     ],
	     "code" : "barrons",
	     "need-cookies" : "yes",
	     #Not sure how to do the title.  Title and date are mixed together in one div
	     "article-title-tag" : {},
	     "article-text-tag" : {"name" : "div", "itemprop" : "articleBody"}
    },
    "businessinsider" : {
	      "urls" : [
	      {"url" : "http://www.businessinsider.com/moneygame",
	      #Article links have a pattern like "-2015-" somewhere in url, also we don't want comments
	      "patterns" : ['^(?!.*comments).*-\d{4}-.*']
	      } 
	      ],
	      "code" : "businessinsider",
	      "need-cookies" : "no",
	      "article-title-tag" : {},
	      "article-text-tag" : {"name":"div","class_":re.compile("col-.*12")}
    },
    "usatoday" : {
		"urls" : [
		{"url" : "https://www.usatoday.com/money",
		"patterns" : ['.*story.*']              
		}],
		"code" : "usatoday",
		"need-cookies" : "no",
		"article-title-tag" : {},
		"article-text-tag" : {"name":"div","itemprop":"mainEntity articleBody"}
    },
    "cnnmoney" : {
		"urls" :[
		{"url" : "http://www.cnn.com/business",
		"patterns" : ['\/\d{4}.*']}         
		],
		"code" : "cnnmoney",
		"need-cookies" : "no",
		"article-title-tag" : {},
		"article-text-tag" : {"name":"div","itemprop":"articleBody"}
    },
	"msn" : {
             "urls" : [
             {"url" : "http://www.msn.com/en-us/money",
             "patterns" : ['.*/en-us/money/.*/ar-.*']},
             {"url" : "https://www.msn.com/en-us/money/markets",
             "patterns" : ['.*/en-us/money/.*/ar-.*']}
             ],
             "code" : "msn",
             "need-cookies" : "no",
             "article-text-tag" : {"name" : "section", "itemprop":"articleBody"},
             "article-title-tag" : {"name" : "h1", "itemprop":"headline"}
    },
    "marketwatch" : {
		"urls" :[
		{"url" : "http://www.marketwatch.com",
		"patterns" : ['.*\/story\/.*']},
		{"url" : "http://www.marketwatch.com/markets/us",
		"patterns" : ['.*\/story\/.*']}
		],
		"code" : "marketwatch",
		"need-cookies" : "no",
		"article-title-tag" : {"name":"h1","itemprop":"headline"},
		"article-text-tag" : {"name" : "div", "itemprop" : "articleBody"}
    },
    "reuters" : {
		"urls" : [
		{"url" : "http://www.reuters.com/finance",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/financeNews?view=page&page=1&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/financeNews?view=page&page=2&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/financeNews?view=page&page=3&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/financeNews?view=page&page=4&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/financeNews?view=page&page=5&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/financeNews?view=page&page=6&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/markets",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/marketsNews?view=page&page=1&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/marketsNews?view=page&page=2&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/marketsNews?view=page&page=3&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/marketsNews?view=page&page=4&pageSize=10",
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.reuters.com/news/archive/marketsNews?view=page&page=5&pageSize=10",
		"patterns" : ['\/article\/.*']}
		],
		"code" : "reuters",
		"need-cookies" : "no",
		"article-title-tag" : {},
		"article-text-tag" : {"name" : "div", "class_" :re.compile('body') }
    },
    "apnews" : {
		"urls" : [
		{"url" : "http://www.apnews.com", 
		"patterns" : ['\/article\/.*']},
		{"url" : "http://www.apnews.com/hub/business", 
		"patterns" : ['\/article\/.*']}
		],
		"code" : "apnews",
		"need-cookies" : "no",
		"article-title-tag" : {},
		"article-text-tag" : {"name" : "div", "class_" : ["Article"]}
    },
    "thestreet" : {
		"urls" : [
		{"url" : "http://www.thestreet.com", 
		"patterns" : ['.*-\d+$']}],
		"code" : "thestreet",
		"need-cookies" : "no",
		"article-title-tag" : {},
		"article-text-tag" : {"name" : "div", "class_" : ["article__body"]}
    },
    "realmoney" : {
		"urls" : [
		{"url" : "http://realmoney.thestreet.com",
		"patterns" : ['.*\d+']}],
		"code" : "realmoney",
		"need-cookies" : "no",
		"article-title-tag" : {},
		"article-text-tag" : {"name" : "div", "itemprop" : "articleBody"}
    },
    "zerohedge" : {
		"urls" : [
		{"url" : "http://www.zerohedge.com",
		"patterns" : ['.*\/news\/.*','.*\/geopolitical\/.*','.*\/economics\/.*','.*\/markets\/.*','.*\/technology\/.*','.*\/political\/.*','.*\/health\/.*','.*\/energy\/.*']}                
		],
		"code" : "zerohedge",
		"need-cookies" : "no",
		"article-title-tag" : {},
		#"article-text-tag" : {"name" : "div", "class_" : ["node__content"]}
		"article-text-tag" : {"name":"div","class_":re.compile("NodeContent_mainContent.*")}
    },
    "rttnews" : {
		"urls" : [
		{"url" : "http://www.rttnews.com",
		"patterns" : ['.*\d{6}']}              
		],
		"code" : "rttnews",
		"need-cookies" : "no",
		"article-title-tag" : {},
		"article-text-tag" : {"name" : "div",  "class_" : "storyBody"}
    },
    "seeitmarket" : {
                "urls" : [
                {"url" : "http://www.seeitmarket.com",
                "patterns" : ['http:\/\/www.seeitmarket.com\/.+\d+']}],
                "code" : "seeitmarket",
                "need-cookies" : "no",
                "article-title-tag" : {},
                "article-text-tag" : {"name" : "div", "class_" : ["post-content"]}
    },
    "armstrong" : {
                "urls" : [
                {"url" : "https://www.armstrongeconomics.com/",
                "patterns" : ['.*\/international-news\/north_america\/.*','.*market-talk.*']}
                ],
                "code" : "armstrong",
                "need-cookies" : "no",
                "article-title-tag" : {},
                "article-text-tag" : {"name" : "div", "class_" : ["theContent"]}
    }
}

