class Compte:
   num_compte = 0
   def _init_(self,solde):
       Compte.num_compte+=1
       self.numCompte=Compte.num_compte
       self.solde=solde

class Clients:
    def _init_(self,prenom,nom,email,adresse,compte):
        self.prenom=prenom
        self.nom=nom 
        self.email=email
        self.adresse=adresse
        self.compte=Compte

class list_Client:
    def _init_(self,Clients):
        self.Clients=Clients

cp1=Compte(1000)
cp2=Compte(2000)
cp3=Compte(3000)
c1=Clients("El aaouani","Youssef","youssefcurvasud1949@gmail.com","Sidi Bennour")
c2=Clients("Saber","Marouan","marouansaber@gmail.com","Casablanca")
c3=[c1,c2]
Lc=list_Client(c3)


