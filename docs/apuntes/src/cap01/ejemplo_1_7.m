function ejemplo_1_7()
  % Ejemplo 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.6, pp. 16–17): potencia de cada elemento de un circuito.
  % Elementos 2 y 3 modelados como resistores R = v/i. Planteo MNA: incógnitas [va; vb; I; iV], con I la
  % corriente de control (de a a b por R2) e iV la de la fuente de 20 V, de + a -, por dentro.
  % Respuesta del libro: p1 = -100 W, p2 = 60 W, p3 = 48 W, p4 = -8 W. La suma de las potencias es cero.
  R2 = 12/5; R3 = 8/6;   % Ω
  A = [0,  0,     1,        1;    % nodo a: I + iV = 0
       0,  1/R3, -1 - 0.2,  0;    % nodo b: vb/R3 - I - 0.2 I = 0
       1, -1,    -R2,       0;    % elemento 2: va - vb = R2 I
       1,  0,     0,        0];   % fuente: va = 20
  b = [0; 0; 0; 20];
  x = A \ b;
  va = x(1); vb = x(2); I = x(3); iV = x(4);
  P = [va*iV, (va - vb)*I, vb^2/R3, vb*(-0.2*I)];   % fuente de 20 V, elementos 2 y 3, fuente 0.2I
  suma = round(sum(P)*1e9)/1e9 + 0;                 % sin el ruido de redondeo (ni -0)
  printf('p1 = %.6g W\n', P(1));
  printf('p2 = %.6g W\n', P(2));
  printf('p3 = %.6g W\n', P(3));
  printf('p4 = %.6g W\n', P(4));
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
