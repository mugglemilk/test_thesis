from .repository import SynonymRepository
from api.poem.service import _rhymes, _syllabify 

def _is_recommended(source, candidate):
    src_syls = _syllabify(source) 
    cand_syls = _syllabify(candidate) 
    if not src_syls or not cand_syls:
        return False
    if len(src_syls) != len(cand_syls):
        return False
    return _rhymes(src_syls[-1], cand_syls[-1]) 

class SynonymService:
    def __init__(self, repo: SynonymRepository):
        self._repo = repo

    def lookup(self, word: str) -> dict:
        syns = self._repo.get_synonyms(word)
        print(f"ผลลัพธ์ที่ได้จาก Database: {syns}") 
        if syns is not None:
            return {"word": word, 
                    "synonyms": syns, 
                    "recommended": [s for s in syns if _is_recommended(word, s)]} 
        
        canonical = self._repo.get_canonical(word) 
        if canonical is not None: 
            all_syns = self._repo.get_synonyms(canonical) 
            synonyms = [s for s in all_syns if s != word] 
            return {"word": word, 
                    "synonyms": [canonical] + synonyms, 
                    "recommended": [s for s in synonyms if _is_recommended(word, s)]} 
        
        return {"word": word, "synonyms": [], "recommended": []} 
         
        