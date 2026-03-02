from parser import extract_text_from_pdf
from preprocess import preprocess_text
from matcher import compute_match_score
from skills import detect_skill_gap
from suggestions import generate_feedback

print('Modules imported successfully')
res = 'Experienced in Python, SQL, machine learning.'
jd = 'Looking for Python and deep learning skills with SQL knowledge.'
res_cl = preprocess_text(res)
jd_cl = preprocess_text(jd)
score, raw = compute_match_score(res_cl, jd_cl)
print('Score', score)
missing = detect_skill_gap(res_cl, jd_cl)
print('Missing', missing)
print('Feedback', generate_feedback(score, missing))
