from django.db import models

# http://127.0.0.1:8000/admin/ 을 수정하는 파일
# Create your models here.
class Post(models.Model):
    title = models.CharField("포스트 제목",max_length=200)
    content = models.TextField("포스트 내용")
    thumbnail = models.ImageField("썸네일 이미지", upload_to="post", blank=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    content = models.TextField("댓글 내용")

    def __str__(self):
        return f"{self.post.title}의 댓글 (ID:{self.id})"