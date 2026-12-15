function ejemplo_3_10()
  % Ejemplo 3.10 (Alexander y Sadiku, 3.ª ed., sección 3.8, pp. 105–106): tensiones de nodo, como con PSpice.
  % Planteo MNA: incógnitas [v1; v2; v3; iV], con iV la corriente por la fuente de 120 V, de + a −.
  % Respuesta del libro: V1 = 120 V, V2 = 81.29 V, V3 = 89.032 V.
  A = [1/20,  -1/20,              0,           1;    % nodo 1: (v1 − v2)/20 + iV = 0
       -1/20, 1/20 + 1/30 + 1/10, -1/10,       0;    % nodo 2
       0,     -1/10,              1/10 + 1/40, 0;    % nodo 3: entran 3 A
       1,     0,                  0,           0];   % fuente: v1 = 120
  b = [0; 0; 3; 120];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3); iV = x(4);
  P = [(v1 - v2)^2/20, v2^2/30, (v2 - v3)^2/10, v3^2/40, v1*iV, -3*v3];   % R 20, 30, 10 y 40 Ω, V 120 V, I 3 A
  suma = round((sum(P)) * 1e9) / 1e9 + 0;   % sin el ruido de redondeo (ni −0)
  printf('V1 = %.6g V\n', v1);
  printf('V2 = %.6g V\n', v2);
  printf('V3 = %.6g V\n', v3);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
