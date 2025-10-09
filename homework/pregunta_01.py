# pylint: disable=import-outside-toplevel
# pylint: disable=line-too-long
# flake8: noqa
"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""
import zipfile,os, glob
import pandas as pd 

# Extrayendo los archivos
with zipfile.ZipFile('files/input.zip', "r") as zip_ref:
    zip_ref.extractall()

root = 'input'
subfolders = next(os.walk(root))
list_folders = list()

for sub in subfolders[1]:
    try:
        list_folders.append(next(os.walk(root+'/'+sub)))
    except StopIteration:
        break

# Creando los path de test y train
path_test = [list_folders[0][0]+"/"+"".join(x) for x in list_folders[0][1]]
path_train = [list_folders[1][0]+"/"+"".join(x) for x in list_folders[1][1]]
# print(path_test)

# funcion que recibe un path (train o test) y un texto para nombrar el .csv
# genera un archivo .csv a raiz de un df limpio
# Lee todos los .txt de un folder determinado y el foldername respectivo
# lo asigna como valor en la columna target
def generator(path_text, text):

    pre_df = list()
    for s in path_text:

        for filename in glob.glob(os.path.join(s, '*.txt')):
            with open(filename) as f:
                
                current_folder = os.path.basename(s)
                x = ["".join(x)+"|"+current_folder for x in f.read().split("¬")]
                pre_df.append(x)

    df = pd.DataFrame(pre_df, columns=['base'])

    df[['phrase','target']] = df['base'].str.split("|", expand=True)

    df_final = df[['phrase','target']]

    folder_path = 'files/output'
    file_path = os.path.join(folder_path, f'{text}_dataset.csv')

    os.makedirs(folder_path, exist_ok=True)

    df_final.to_csv(file_path,index=False)

    return df_final

def pregunta_01():
    """
    La información requerida para este laboratio esta almacenada en el
    archivo "files/input.zip" ubicado en la carpeta raíz.
    Descomprima este archivo.

    Como resultado se creara la carpeta "input" en la raiz del
    repositorio, la cual contiene la siguiente estructura de archivos:


    ```
    train/
        negative/
            0000.txt
            0001.txt
            ...
        positive/
            0000.txt
            0001.txt
            ...
        neutral/
            0000.txt
            0001.txt
            ...
    test/
        negative/
            0000.txt
            0001.txt
            ...
        positive/
            0000.txt
            0001.txt
            ...
        neutral/
            0000.txt
            0001.txt
            ...
    ```

    A partir de esta informacion escriba el código que permita generar
    dos archivos llamados "train_dataset.csv" y "test_dataset.csv". Estos
    archivos deben estar ubicados en la carpeta "output" ubicada en la raiz
    del repositorio.

    Estos archivos deben tener la siguiente estructura:

    * phrase: Texto de la frase. hay una frase por cada archivo de texto.
    * sentiment: Sentimiento de la frase. Puede ser "positive", "negative"
      o "neutral". Este corresponde al nombre del directorio donde se
      encuentra ubicado el archivo.

    Cada archivo tendria una estructura similar a la siguiente:

    ```
    |    | phrase                                                                                                                                                                 | target   |
    |---:|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|:---------|
    |  0 | Cardona slowed her vehicle , turned around and returned to the intersection , where she called 911                                                                     | neutral  |
    |  1 | Market data and analytics are derived from primary and secondary research                                                                                              | neutral  |
    |  2 | Exel is headquartered in Mantyharju in Finland                                                                                                                         | neutral  |
    |  3 | Both operating profit and net sales for the three-month period increased , respectively from EUR16 .0 m and EUR139m , as compared to the corresponding quarter in 2006 | positive |
    |  4 | Tampere Science Parks is a Finnish company that owns , leases and builds office properties and it specialises in facilities for technology-oriented businesses         | neutral  |
    ```


    """
    # En github está reconociendo esta combinación, no la correcta.
    # Está leyendo train como test y viceversa.
    train, test = generator(path_train,'test'), generator(path_test,'train')
    return train,test


a,b = pregunta_01()
print(a['target'].value_counts())
print(b['target'].value_counts())

