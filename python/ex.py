class Client:
    def __init__(self,nom,prenom,email,adresse,comptes):
        self.nom=nom
        self.prenom=prenom
        self.email=email
        self.adresse=adresse
        self.comptes=comptes
    def return_nom(self):
            return self .nom
class Compte:
      cpt=0
      def __init__(self,solde):
          Compte.cpt+=1
          self.numCompte=Compte.cpt
          self.Solde=solde
class ListeClient:
    def __init__(self,clients):
         self.clients=clients
    def find_by_nom(self,name):
         for i in self.clients:
             if i in self.clients:
                 return i
         return None 
cp1=Compte(15000)
cp2=Compte(10000)
cp3=Compte(25000)
 
c1=Client("Youssef","El aaouani","youssefcurvasud1949@gmail.com","Hay anouar Sidi Bennour",[cp1,cp2])
c2=Client("Marouan","Saber","marouan@email.com","el maghrib el jadid Casablanca",[cp3])

Lc=ListeClient([c1,c2])

Lc.find_by_nom("Anas")








