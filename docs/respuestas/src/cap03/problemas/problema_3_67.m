function problema_3_67()
  % Problema 3.67 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección con una fuente controlada.
  % G por inspección; la fuente controlada 3Vo = 3(v2 − v3) pasa a la izquierda (figura 3.111).
  A = [1/10 + 1/4, -1/4 - 3,        3;      % nodo v1: entra 3Vo, sale 2 A
       -1/4,       1/4 + 1/5 + 1/2, -1/2;   % nodo v2
       0,          -1/2,            1/2];   % nodo v3
  b = [-2; 0; 2 + 4];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('ecuaciones = %s\n', '0.35v1 − 0.25v2 = 3Vo − 2, −0.25v1 + 0.95v2 − 0.5v3 = 0, −0.5v2 + 0.5v3 = 6, con Vo = v2 − v3');
  printf('Vo = %.6g V\n', v2 - v3);
end
