function ejemplo_3_2()
  % Ejemplo 3.2 (Alexander y Sadiku, 3.ª ed., sección 3.2, pp. 86–88): nodal con una fuente de corriente controlada.
  % Ecuación (3.2.6) del libro: LCK en los nodos 1, 2 y 3, con ix = (v1 − v2)/2 (figura 3.5).
  % Respuesta del libro: v1 = 4.8 V, v2 = 2.4 V, v3 = −2.4 V.
  A = [3,  -2, -1;   % nodo 1: 3 = (v1 − v3)/4 + (v1 − v2)/2, por 4
       -4, 7,  -1;   % nodo 2: (v1 − v2)/2 = (v2 − v3)/8 + v2/4, por 8
       2,  -3, 1];   % nodo 3: (v1 − v3)/4 + (v2 − v3)/8 = 2ix, por 8 y entre 3
  b = [12; 0; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
