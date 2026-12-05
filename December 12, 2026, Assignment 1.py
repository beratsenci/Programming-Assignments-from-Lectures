su_sicakligi_girdisi = float(input("Lütfen Suyunuzun Sıcaklığını Giriniz. "))
if su_sicakligi_girdisi <= 0:
    print("Suyunuz Şu Anda Katı Bir Hâlde.")
elif su_sicakligi_girdisi <= 100 and su_sicakligi_girdisi >= 1:
    print("Suyunuz Şu Anda Sıvı Bir Hâlde.")
else:
    print("Suyunuz Şu Anda Gaz Bir Hâlde.")
