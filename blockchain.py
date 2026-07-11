from flask import Flask, request, jsonify
from flask_cors import CORS
from web3 import Web3


app = Flask(__name__)

CORS(app)


# Connect Ethereum local blockchain
web3 = Web3(
    Web3.HTTPProvider(
        "http://127.0.0.1:7545"
    )
)


# Smart contract address
contract_address = "YOUR_CONTRACT_ADDRESS"


abi = [
    {
        "inputs": [
            {"internalType":"string","name":"certificateID","type":"string"}
        ],
        "name":"verifyCertificate",
        "outputs":[
            {"internalType":"string","name":"","type":"string"},
            {"internalType":"string","name":"","type":"string"},
            {"internalType":"string","name":"","type":"string"},
            {"internalType":"uint256","name":"","type":"uint256"},
            {"internalType":"bool","name":"","type":"bool"}
        ],
        "stateMutability":"view",
        "type":"function"
    }
]


contract = web3.eth.contract(
    address=contract_address,
    abi=abi
)



@app.route("/verify", methods=["POST"])
def verify():

    data=request.json

    certificate_id=data["certificateID"]


    result = contract.functions.verifyCertificate(
        certificate_id
    ).call()


    response={
        "student":result[0],
        "degree":result[1],
        "university":result[2],
        "year":result[3],
        "valid":result[4]
    }


    return jsonify(response)



if __name__=="__main__":
    app.run(debug=True)
    <!DOCTYPE html>

<html>

<head>

<title>
Certificate Verification
</title>


<style>

body{
font-family:Arial;
text-align:center;
margin-top:50px;
}


input,button{

padding:10px;
margin:10px;

}

#result{

font-size:18px;

}

</style>


</head>


<body>


<h1>
Academic Certificate Verification
</h1>


<input 
id="certificateID"
placeholder="Enter Certificate ID">


<button onclick="verify()">
Verify
</button>


<div id="result"></div>



<script>


function verify(){


let id =
document.getElementById(
"certificateID"
).value;



fetch(
"http://127.0.0.1:5000/verify",
{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

certificateID:id

})

}

)

.then(response=>response.json())

.then(data=>{


document.getElementById(
"result"
).innerHTML=


`
<h3>Certificate Details</h3>

Student:
${data.student}

<br>

Degree:
${data.degree}

<br>

University:
${data.university}

<br>

Year:
${data.year}

<br>

Status:
${data.valid?"Verified":"Invalid"}

`;

});


}


</script>


</body>

</html>