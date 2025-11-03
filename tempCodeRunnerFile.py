import tkinter as tk

def tampilkan_hasil():

    label_hasil.config(text="Hasil Prediksi: Teknologi Informasi")

jendela = tk.Tk()
jendela.title("Prediksi Prodi Pilihan")
jendela.geometry("400x500")

label_judul = tk.Label(jendela, 
                      text="APLIKASI PREDIKSI PRODI", 
                      font=("Arial", 14, "bold"))
label_judul.pack(pady=20)

label_matematika = tk.Label(jendela, text="Matematika:")
label_matematika.pack()
input_matematika = tk.Entry(jendela)
input_matematika.pack(pady=5)

label_fisika = tk.Label(jendela, text="Fisika:")
label_fisika.pack()
input_fisika = tk.Entry(jendela)
input_fisika.pack(pady=5)

label_kimia = tk.Label(jendela, text="Kimia:")
label_kimia.pack()
input_kimia = tk.Entry(jendela)
input_kimia.pack(pady=5)

label_biologi = tk.Label(jendela, text="Biologi:")
label_biologi.pack()
input_biologi = tk.Entry(jendela)
input_biologi.pack(pady=5)

label_bindo = tk.Label(jendela, text="Bahasa Indonesia:")
label_bindo.pack()
input_bindo = tk.Entry(jendela)
input_bindo.pack(pady=5)

label_bing = tk.Label(jendela, text="Bahasa Inggris:")
label_bing.pack()
input_bing = tk.Entry(jendela)
input_bing.pack(pady=5)

label_sejarah = tk.Label(jendela, text="Sejarah:")
label_sejarah.pack()
input_sejarah = tk.Entry(jendela)
input_sejarah.pack(pady=5)

label_geografi = tk.Label(jendela, text="Geografi:")
label_geografi.pack()
input_geografi = tk.Entry(jendela)
input_geografi.pack(pady=5)

label_ekonomi = tk.Label(jendela, text="Ekonomi:")
label_ekonomi.pack()
input_ekonomi = tk.Entry(jendela)
input_ekonomi.pack(pady=5)

label_sosiologi = tk.Label(jendela, text="Sosiologi:")
label_sosiologi.pack()
input_sosiologi = tk.Entry(jendela)
input_sosiologi.pack(pady=5)

tombol_prediksi = tk.Button(jendela, 
                           text="HASIL PREDIKSI", 
                           command=tampilkan_hasil,
                           bg="blue",
                           font=("Arial Black", 12))
tombol_prediksi.pack(pady=20)

label_hasil = tk.Label(jendela, 
                      text="Hasil Prediksi : ", 
                      font=("Arial Black", 18, "bold"),
                      fg="Black")
label_hasil.pack(pady=10)

jendela.mainloop()