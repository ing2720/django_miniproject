from django.db import models

# Create your models here.

# Model = DB의 테이블
# Field = DB의

class Bookmark(models.Model):
    name = models.CharField('이름, max_length=100')
    url = models.URLField('URL')
    created_at = models.DateTimeField('생성일시', auto_now_add=True)
    updated_at = models.DateTimeField('수정일시', auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '북마크'
        verbose_name_plural = '북마크 목록'

# makemigrations =>migration.py 파일을 생성
# 실제 DB에는 영향이 안가며 -> 실제 DB에 넣기 위한 정의 하는 파일을 생성
# makemigrations => 깃의 commit -> github에 적용 되지 않으며, 커밋 기록 -< DB에 적용 되지 않는다 대신 디비에 적용할 파일이 생성됨
# migration -> 깃의 push -> github에 적용가능하며 -> DB또한 적용이 됨
