# Day 34 – Execution Engine Testing

## Languages Tested

* Python
* JavaScript

## Successful Execution

### Python

Result:

* Code executed successfully
* stdout captured correctly

### JavaScript

Result:

* Code executed successfully
* stdout captured correctly

---

## Runtime Errors

### Python

Test:
print(x)

Result:

* NameError captured
* stderr captured correctly

### JavaScript

Test:
console.log(x)

Result:

* ReferenceError captured
* stderr captured correctly

---

## Timeout Handling

### Python

Test:
while True:
pass

Result:

* Execution terminated after timeout

### JavaScript

Test:
while(true){}

Result:

* Execution terminated after timeout

---

## Output Capture

Result:

* stdout captured successfully for both languages

---

## Error Capture

Result:

* stderr captured successfully for both languages

---

## Output Size Protection

Test:
Large stdout generation

Result:

* Output truncated correctly
* Truncation flag returned

---

## Memory Limits

Status:
Not implemented yet

Reason:
Memory isolation will be added during sandbox/containerization phase.

---

## Lessons Learned

* subprocess.run() can safely capture stdout and stderr.
* Timeout protection prevents infinite loops.
* Output limits prevent abuse and oversized responses.
* Separate execution runners can support multiple languages.
* Cleanup and monitoring are important for long-term stability.
