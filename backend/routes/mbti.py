from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/mbti", tags=["mbti"])


# MBTI診断用の質問データを初期化
def init_mbti_questions(db: Session):
    # 既に質問が存在する場合はスキップ
    if db.query(models.MBTIQuestion).first():
        return
    
    questions = [
        # E/I (外向/内向)
        {"question_text": "パーティーや社交イベントで活力を得ることができる", "dimension": "E", "is_reverse": False, "order_num": 1},
        {"question_text": "一人の時間を過ごすことで充電できる", "dimension": "I", "is_reverse": False, "order_num": 2},
        {"question_text": "多くの人と話すのが好きだ", "dimension": "E", "is_reverse": False, "order_num": 3},
        {"question_text": "深い会話を少数の人とする方が好きだ", "dimension": "I", "is_reverse": False, "order_num": 4},
        
        # S/N (感覚/直観)
        {"question_text": "具体的な事実や詳細に注目する", "dimension": "S", "is_reverse": False, "order_num": 5},
        {"question_text": "全体像やパターンを見るのが得意だ", "dimension": "N", "is_reverse": False, "order_num": 6},
        {"question_text": "実用的で現実的なアプローチを好む", "dimension": "S", "is_reverse": False, "order_num": 7},
        {"question_text": "可能性や将来について考えるのが好きだ", "dimension": "N", "is_reverse": False, "order_num": 8},
        
        # T/F (思考/感情)
        {"question_text": "論理的な分析に基づいて決定を下す", "dimension": "T", "is_reverse": False, "order_num": 9},
        {"question_text": "人々の感情を考慮して決定を下す", "dimension": "F", "is_reverse": False, "order_num": 10},
        {"question_text": "客観的な真実を重視する", "dimension": "T", "is_reverse": False, "order_num": 11},
        {"question_text": "調和と共感を大切にする", "dimension": "F", "is_reverse": False, "order_num": 12},
        
        # J/P (判断/知覚)
        {"question_text": "計画を立てて物事を進めるのが好きだ", "dimension": "J", "is_reverse": False, "order_num": 13},
        {"question_text": "柔軟性を持って状況に適応する方が好きだ", "dimension": "P", "is_reverse": False, "order_num": 14},
        {"question_text": "期限や締め切りを守ることが重要だ", "dimension": "J", "is_reverse": False, "order_num": 15},
        {"question_text": "選択肢を開いたままにしておくのが好きだ", "dimension": "P", "is_reverse": False, "order_num": 16},
    ]
    
    for q in questions:
        db_question = models.MBTIQuestion(**q)
        db.add(db_question)
    
    db.commit()


@router.get("/questions", response_model=List[schemas.MBTIQuestionResponse])
def get_mbti_questions(db: Session = Depends(get_db)):
    # 質問がない場合は初期化
    init_mbti_questions(db)
    
    questions = db.query(models.MBTIQuestion).order_by(models.MBTIQuestion.order_num).all()
    return questions


@router.post("/submit", response_model=schemas.MBTIResult)
def submit_mbti_answers(
    submission: schemas.MBTISubmission,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    # スコアを集計
    scores = {"E": 0, "I": 0, "S": 0, "N": 0, "T": 0, "F": 0, "J": 0, "P": 0}
    
    for answer in submission.answers:
        question = db.query(models.MBTIQuestion).filter(
            models.MBTIQuestion.id == answer.question_id
        ).first()
        
        if not question:
            continue
        
        # スコアを加算 (1-5のスケール)
        dimension = question.dimension
        scores[dimension] += answer.score
    
    # MBTIタイプを決定
    mbti_type = ""
    mbti_type += "E" if scores["E"] > scores["I"] else "I"
    mbti_type += "S" if scores["S"] > scores["N"] else "N"
    mbti_type += "T" if scores["T"] > scores["F"] else "F"
    mbti_type += "J" if scores["J"] > scores["P"] else "P"
    
    # ユーザーのMBTIタイプを更新
    current_user.mbti_type = mbti_type
    db.commit()
    
    return {
        "mbti_type": mbti_type,
        "dimensions": scores
    }


@router.get("/result", response_model=schemas.MBTIResult)
def get_mbti_result(
    current_user: models.User = Depends(auth.get_current_active_user)
):
    if not current_user.mbti_type:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="MBTI診断がまだ完了していません"
        )
    
    return {
        "mbti_type": current_user.mbti_type,
        "dimensions": {}
    }
