# -*- coding: utf-8 -*-
"""Harvest arXiv papers by institution core authors (metadata only)."""
import json, os, re, sys, time, urllib.parse
import requests

OUT = "data/arxiv_authors"
os.makedirs(OUT, exist_ok=True)
S = requests.Session(); S.trust_env = False
AI_CATS = {"cs.AI","cs.CV","cs.CL","cs.LG","cs.RO","cs.NE","cs.MA","cs.IR","cs.SD","cs.HC",
           "stat.ML","eess.AS","eess.IV","eess.SP","q-bio.NC","math.OC","physics.comp-ph"}

AUTHORS = {
"googledeepmind": ["Demis Hassabis","Shane Legg","Oriol Vinyals","Koray Kavukcuoglu","David Silver",
  "Volodymyr Mnih","Alex Graves","Karen Simonyan","Andrew Zisserman","Nando de Freitas","Jack Rae",
  "Tim Rocktäschel","Jakob Foerster","Thore Graepel","Danilo Rezende","Sander Dieleman","Aäron van den Oord",
  "Remi Lam","Jonas Adler","Suman Ravuri","George Papamakarios","Jeff Dean","Quoc V. Le"],
"stanford": ["Fei-Fei Li","Christopher D. Manning","Percy Liang","Chelsea Finn","Jure Leskovec",
  "Stefano Ermon","Leonidas Guibas","Silvio Savarese","Dorsa Sadigh","Jiajun Wu","Noah Goodman",
  "Dan Jurafsky","Christopher Ré","Matei Zaharia","James Zou","Juan Carlos Niebles","Ruohan Gao",
  "Shuran Song","Jeannette Bohg","Karen Liu"],
"berkeley": ["Pieter Abbeel","Sergey Levine","Dawn Song","Trevor Darrell","Alexei A. Efros","Jitendra Malik",
  "Michael I. Jordan","Ion Stoica","Joseph E. Gonzalez","Kurt Keutzer","Stuart Russell","Anca Dragan",
  "Ken Goldberg","Angjoo Kanazawa","Ren Ng","Bruno Olshausen","Avideh Zakhor","David Bamman"],
"mit": ["Tomaso Poggio","Josh Tenenbaum","Antonio Torralba","Phillip Isola","William T. Freeman",
  "Fredo Durand","Dina Katabi","Regina Barzilay","Tommi Jaakkola","Leslie Kaelbling","Russ Tedrake",
  "Daniela Rus","Julie Shah","Polina Golland","Manolis Kellis","Vincent Sitzmann","Wojciech Matusik"],
"cmu": ["Takeo Kanade","Martial Hebert","Sebastian Scherer","Kris Kitani","Yaser Sheikh","Deva Ramanan",
  "Abhinav Gupta","Katerina Fragkiadaki","Ruslan Salakhutdinov","Graham Neubig","Eduard Hovy",
  "Jaime Carbonell","Tom M. Mitchell","Manuela Veloso","Reid Simmons","Howie Choset","Aaron Steinfeld",
  "Henny Admoni","Zachary Manchester"],
"meta": ["Yann LeCun","Piotr Dollár","Ross Girshick","Kaiming He","Laurens van der Maaten","Hervé Jégou",
  "Edouard Grave","Armand Joulin","Guillaume Lample","Timothée Lacroix","Angela Fan","Holger Schwenk",
  "Marc'Aurelio Ranzato","Jason Weston","Douwe Kiela","Sebastian Riedel","Luke Zettlemoyer","Mike Lewis",
  "Alexis Conneau","Myle Ott","Veselin Stoyanov","Naman Goyal","Sergey Edunov"],
"openai": ["Ilya Sutskever","Wojciech Zaremba","John Schulman","Alec Radford","Jong Wook Kim",
  "Aditya Ramesh","Prafulla Dhariwal","Alex Nichol","Mark Chen","Jakub Pachocki","Barret Zoph",
  "Liam Fedus","Noam Brown","Hunter Lightman","Karl Cobbe","Long Ouyang","Ryan Lowe","Jan Leike",
  "Jeffrey Wu","Rewon Child","David Luan","Harri Edwards","Yura Burda"],
"anthropic": ["Dario Amodei","Jared Kaplan","Sam McCandlish","Tom Brown","Chris Olah","Nelson Elhage",
  "Tristan Hume","Catherine Olsson","Nicholas Joseph","Ben Mann","Danny Hernandez","Evan Hubinger",
  "Nicholas Carlini","Jack Clark","Jan Leike","Amanda Askell","Yuntao Bai","Saurav Kadavath",
  "Sandipan Kundu","Kamal Ndousse","Deep Ganguli","Tom Henighan","Jackson Kernion"],
"microsoft": ["Kaiming He","Jian Sun","Shaoqing Ren","Xiangyu Zhang","Ross Girshick","Bharath Hariharan",
  "Larry Zitnick","John Langford","Eric Horvitz","Christopher Bishop","Andrew Fitzgibbon","Ryen White",
  "Susan Dumais","Jaime Teevan","Ahmed Awadallah","Tie-Yan Liu","Li Deng","Xuedong Huang","Harry Shum",
  "Frank Seide","Jianfeng Gao","Weizhu Chen","Pengcheng He","Shujie Liu","Ming Zhou"],
"nvidia": ["Bryan Catanzaro","Tero Karras","Samuli Laine","Timo Aila","Jaakko Lehtinen","Miika Aittala",
  "Ming-Yu Liu","Ting-Chun Wang","Jun-Yan Zhu","Eli Shechtman","David Luebke","Michael Garland",
  "Matthias Müller","Miles Macklin","Ankur Handa","Yuke Zhu","Jim Fan","Sanja Fidler","Dieter Fox",
  "Jan Kautz","Pavlo Molchanov","Song Han"],
"ai2": ["Oren Etzioni","Hannaneh Hajishirzi","Ali Farhadi","Aniruddha Kembhavi","Noah A. Smith",
  "Luke Zettlemoyer","Iz Beltagy","Matthew E. Peters","Arman Cohan","Doug Downey","Kyle Lo",
  "Lucy Lu Wang","Daniel S. Weld","Jesse Dodge","Dirk Groeneveld","Anas Awadalla","Mitchell Wortsman",
  "Ludwig Schmidt","Sewon Min","Yejin Choi","Chandra Bhagavatula","Peter Clark","Ashish Sabharwal"],
"mila": ["Yoshua Bengio","Aaron Courville","Pascal Vincent","Ian Goodfellow","Dzmitry Bahdanau",
  "Kyunghyun Cho","Junyoung Chung","Caglar Gulcehre","Razvan Pascanu","Hugo Larochelle",
  "Simon Lacoste-Julien","Jackie Cheung","Doina Precup","Joelle Pineau","Laurent Charlin",
  "Christopher Pal","Guillaume Lajoie","Blake Richards","Irina Rish","Jian Tang","Will Hamilton",
  "Petar Veličković","Michal Valko"],
"eth": ["Marc Pollefeys","Andreas Krause","Thomas Hofmann","Ryan Cotterell","Ce Zhang","Davide Scaramuzza",
  "Roland Siegwart","Marco Hutter","Luc Van Gool","Konrad Schindler","Joachim Buhmann",
  "Olga Sorkine-Hornung","Markus Gross","Barbara Solenthaler","Stelian Coros","Robert Katzschmann",
  "Rolf Pfeifer","Helmut Hauser","Daniel Cremers","Michael Black"],
"epfl": ["Pascal Fua","Aude Billard","Auke Ijspeert","Alexandre Alahi","Martin Jaggi","Boi Faltings",
  "Rachid Guerraoui","Willy Zwaenepoel","Babak Falsafi","Edouard Bugnion","Antoine Bosselut",
  "Robert West","Volkan Cevher","Sabine Süsstrunk","Jean-Philippe Thiran","Mathieu Salzmann",
  "Paolo Favaro","Michael Gastpar","Nicolas Flammarion"],
"oxford": ["Andrew Zisserman","Andrea Vedaldi","Philip H. S. Torr","Yee Whye Teh","Phil Blunsom",
  "Stephen Roberts","Ingmar Posner","Paul Newman","Michael Osborne","Jakob Foerster",
  "Michael Wooldridge","Ian Horrocks","Thomas Lukasiewicz","Marta Kwiatkowska","Nick Bostrom",
  "Anders Sandberg","Toby Ord","Sandra Wachter","Brent Mittelstadt","Luc Rocher"],
"tsinghua": ["Andrew Chi-Chih Yao","Jun Zhu","Jie Tang","Maosong Sun","Zhiyuan Liu","Yang Liu",
  "Juanzi Li","Lei Hou","Yuxiao Dong","Jifeng Dai","Xinggang Wang","Xiang Bai","Yujia Qin",
  "Yankai Lin","Zhengyan Zhang","Guoyang Zeng","Jie Zhou","Rui Yan","Ji-Rong Wen","Jian Pei"],
"shanghai": ["Dahua Lin","Yu Qiao","Wenhai Wang","Jifeng Dai","Zhe Chen","Weiyun Wang","Yi Wang",
  "Kunchang Li","Yizhou Wang","Yinan He","Limin Wang","Xizhou Zhu","Lewei Lu","Tong Lu",
  "Jiaqi Wang","Wenwei Zhang","Kai Chen","Zhiqi Li","Zhenhang Huang","Haian Huang"],
}

def parse(xml, inst, author):
    recs = []
    for m in re.finditer(r"<entry>(.*?)</entry>", xml, re.S):
        e = m.group(1)
        def g(tag):
            mm = re.search(r"<%s[^>]*>(.*?)</%s>" % (tag, tag), e, re.S)
            return re.sub(r"\s+", " ", mm.group(1)).strip() if mm else ""
        aid = g("id"); title = g("title"); pub = g("published"); summ = g("summary")
        cats = re.findall(r'<category term="([^"]+)"', e)
        if not any(c in AI_CATS for c in cats): continue
        recs.append({"inst": inst, "arxiv_id": aid.split("/abs/")[-1], "title": title,
                     "published": pub, "abstract": summ, "cats": cats,
                     "authors": re.findall(r"<name>(.*?)</name>", e), "via_author": author})
    return recs

def main():
    insts = sys.argv[1:] or list(AUTHORS)
    maxa = int(os.environ.get("MAX_AUTHORS", "99"))
    maxr = int(os.environ.get("MAX_RESULTS", "200"))
    allrecs = {}
    log = open("data/arxiv_authors_progress.log", "a", buffering=1)
    for inst in insts:
        path = os.path.join(OUT, inst + ".json")
        if os.path.exists(path):
            allrecs[inst] = json.load(open(path)); continue
        seen = set(); recs = []
        for au in AUTHORS[inst][:maxa]:
            q = urllib.parse.urlencode({"search_query": 'au:"%s"' % au, "max_results": maxr,
                                        "sortBy": "submittedDate", "sortOrder": "descending"})
            try:
                r = S.get("http://export.arxiv.org/api/query?" + q, timeout=60)
                if r.status_code != 200:
                    log.write("%s %s HTTP %s\n" % (inst, au, r.status_code)); time.sleep(4); continue
                got = parse(r.text, inst, au)
                n = 0
                for x in got:
                    if x["arxiv_id"] in seen: continue
                    seen.add(x["arxiv_id"]); recs.append(x); n += 1
                log.write("%s %s +%d total=%d\n" % (inst, au, n, len(recs)))
            except Exception as e:
                log.write("%s %s ERR %s\n" % (inst, au, type(e).__name__))
            time.sleep(float(os.environ.get("SLEEP", "3")))
        json.dump(recs, open(path, "w"), ensure_ascii=False)
        allrecs[inst] = recs
        log.write("DONE %s %d\n" % (inst, len(recs)))
    print(json.dumps({k: len(v) for k, v in allrecs.items()}, ensure_ascii=False))

if __name__ == "__main__":
    main()
