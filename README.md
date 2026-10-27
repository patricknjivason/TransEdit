# TransEdit
est une logiciel libre baser la transcription et traduction audio 
pour les videos et les mp3 

tout les codes backend sont ecrit en python et pour la GUI est aussi en python avec le framework Pyside6 
pour profiter du framework Qt de c++ aevc les gestions de threads

les outils utiliser dans le TransEdit est :
  Demucs pour la separation audio et les precisions
  Whisper-x pour traduction avec plus de 1000 langue disponible
  Openvoice pour conserver les intonations et la frequnces du binaire audio separer
  fast-Whisper pour la reimplemetation de binaire en gereant la longuer entre video et audio 

Dans Demucs la separation se fait dans ces etape precis pour conserver l' etat bianire
  
