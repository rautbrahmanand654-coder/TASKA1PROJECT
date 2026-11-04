#include<stdio.h>
void main(){
    int n, i,s=0;
    printf("Enter a number:");
    scanf("%d", &n);
    for(i=1;i<=n;i++){
        s=s+i;
    }
    printf("sum of first %d natural numbers is %d\n",n,s);

}