try:
	import oqs
except ImportError:  # pragma: no cover - depends on environment
	oqs = None


class trial:
    def __init__(self):
    #create a variable where one can select the algo of their choice
        self.algo = 'ML-KEM_512' 
    
    
    # prints the available algos so far
    def check_algos(self):
        print("Enabled KEMs:", oqs.get_enabled_kem_mechanisms())

    def req_alg(self):
        with oqs.KeyEncapsulation(self.algo) as client:
            with oqs.KeyEncapsulation(self.algo) as server:
                
            # client generates keys;
                self.public_kry_c = client.generate_keypair()
                self.ciphertext, self.shared_secret_server = server.encap_secret(self.public_kry_c)

                # The client decapsulates the server's ciphertext to obtain the shared secret
            self.shared_secret_client = client.decap_secret(self.ciphertext)
        return 0
