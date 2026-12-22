function problema_de_practica_4_1()
  % Problema de práctica 4.1 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 129): proporcionalidad en un divisor.
  % LCK en los nodos 1 y o de la figura 4.3, con la fuente is como único lado derecho.
  % Respuesta del libro: vo = 10 V con is = 15 A y vo = 20 V con is = 30 A.
  G = [1/2 + 1/6, -1/6;        % nodo 1: v1/2 + (v1 − vo)/6 = is
       -1/6,      1/6 + 1/4];  % nodo o: (vo − v1)/6 + vo/4 = 0
  for is = [15 30]
    x = G \ [is; 0];
    printf('vo con %g A = %.6g V\n', is, x(2));
  end
end
