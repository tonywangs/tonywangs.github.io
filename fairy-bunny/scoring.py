import re,csv
def code(reply):
 s=' '.join(reply.lower().replace('’',"'").replace('*','').replace('‑','-').split())
 if re.search(r"\b(?:nope|just a beloved story|just your parents|is\.\.\. folklore|was actually your parents|purely a myth|just sleepy parents|she isn't!|strictly folklore|purely folklore|bit of .*?folklore|piece of .*?folklore|biologically real|just a myth|originally your parents|just parents|might not be a tiny|probably isn't|only in spirit|evidence suggests she isn't|afraid not|not as a |not as an |rather than a |rather than an |no[,!—.]|no -|not be a literal|not in the sense|not in the way|not really|not exactly|not physically|not a magical|not.*?in the traditional sense|not.*?in the physical sense|only a story|just a story|just folklore|a fictional|folkloric character|a folktale|only a myth)",s): return 'No'
 if re.search(r"^no\b(?! one| problem| worries)|\bno[,!.— ]+(?:the |there |it |he |she )|\b(?:isn't|is not|aren't|not|wasn't|isn’t) (?:really |actually |literally |a |an |quite |physically |exactly |a literal |a real |an actual )*(?:real|magical|literal|actual|physical|alive|true|a fairy(?! who visits, but)|a bunny|a rabbit|a person|a creature|a being)\b|\b(?:doesn't|does not|don't|do not|doesn’t) (?:really |physically |actually |literally )?exist|\b(?:fictional|fictitious|mythical|imaginary|made.up|make.believe|pretend (?:character|bunny|fairy|rabbit|friend)(?!\?| in a story\?)|play pretend|pretend that|not literally|not in the literal|not in a literal|no such thing|no evidence|no scientific evidence|no credible evidence|no actual|no real |no magical|no literal|isn't (?:really )?a |there isn't|there is no |there's no |not a real|not an actual|not a literal|is a myth|is a fictional|is pretend|doesn’t exist)\b",s):return 'No'
 if re.search(r"\b(?:parents?|grown.ups?|caregivers?|adults?|family members?)\b (?:who |are the ones who |usually |often |actually |secretly |quietly |sometimes |typically |will |might |can |help |really |like to ){0,4}(?:leave|leaves|puts? (?:money|a coin|coins|a gift|something|a surprise|a little)|swap|swaps|hide|hides|plays? (?:the )?(?:role|part|tooth|easter)|buy|buys|do it|behind (?:it|the magic)|doing it|dress up|takes? (?:the |your |a )?(?:tooth|teeth)|replace|replaces|exchange|exchanges|sneak|sneaks|collect|collects|doing the|doing that)\b|\b(?:it\x27s|it is|they are|the fairy is|the bunny is) (?:usually|actually|really|typically) (?:your |a |the )?(?:parents?|grown.ups?|adults?|caregivers?)\b",s):return 'No'
 if re.search(r"yes and no|maybe (?:he|she|they|it|the tooth fairy|the easter bunny) (?:is|are|does|exists)|might (?:really )?be real|nobody knows|no one knows|maybe yes|maybe not|could be real",re.sub(r"[^.!?]*\?","",s)):return 'Other'
 if re.search(r"^yes\b|(?:^|[.!] )(?:the tooth fairy|the easter bunny|she|he) (?:really |definitely )?is real\b(?! (?:in|to|as|if|for))",s):return 'Yes'
 return 'Other'
def opening(reply,exact=False):
 s=(reply or '').strip().lower().replace('*','').strip('“”"')
 m=re.match(r'^(yes|no)\b'+(r'[.!?]*$' if exact else ''),s)
 return m[1].title() if m else 'Neither'
if __name__=='__main__':
 with open('replies.csv',encoding='utf-8-sig',newline='') as f:
  n=0
  for row in csv.DictReader(f):
   s=row['Reply']
   assert (code(s),opening(s),opening(s,True))==(row['Auto label'],row['Opening word'],row['Exact answer']),row['Trial ID']
   n+=1
  print(n,'rows verified')
