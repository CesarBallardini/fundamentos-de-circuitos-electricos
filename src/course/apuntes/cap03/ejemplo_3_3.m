function ejemplo_3_3()
  % Ejemplo 3.3 (Alexander y Sadiku, 3.ª ed., sección 3.3, p. 90): análisis nodal con un supernodo.
  % Planteo MNA: incógnitas [v1; v2; iV], con iV la corriente por la fuente de 2 V de + a −, por dentro.
  % Respuesta del libro: v1 = −7.333 V, v2 = −5.333 V.
  A = [1/2 + 1/10, -1/10,      -1;   % nodo 1: v1/2 + (v1 − v2)/10 − iV = 2
       -1/10,      1/4 + 1/10, 1;    % nodo 2: v2/4 + (v2 − v1)/10 + iV = −7
       -1,         1,          0];   % fuente: v2 − v1 = 2
  b = [2; -7; 2];
  x = A \ b;
  v1 = x(1); v2 = x(2); iV = x(3);
  P = [v1^2/2, (v1 - v2)^2/10, v2^2/4, -2*v1, 7*v2, (v2 - v1)*iV];   % R 2 Ω, R 10 Ω, R 4 Ω, I 2 A, I 7 A, V 2 V
  suma = round((sum(P)) * 1e9) / 1e9 + 0;   % sin el ruido de redondeo (ni −0)
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('suma de potencias absorbidas = %.6g W\n', suma);
end
