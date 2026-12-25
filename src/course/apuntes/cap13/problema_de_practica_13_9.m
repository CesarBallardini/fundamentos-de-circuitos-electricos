function problema_de_practica_13_9()
  % Problema de práctica 13.9 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 580): un ideal que no se puede reflejar.
  % Nodos a y c, Vb = -2 Va, la corriente que sale por b es -I1/2; Vo = Va - Vc.
  % Respuesta del libro: Vo = 24 V.
  Vs = 60;
  A = [1/4 + 1/8,  -1/8,               1;     % nodo a
       -1,         -1/2,               0.5;   % borne b: (Vb - Vc)/2 = -I1/2
       1/8 - 1,    -(1/8 + 1/2 + 1/8), 0];    % nodo c
  x = A \ [Vs / 4; 0; 0];
  Va = x(1); Vc = x(2); I1 = x(3);
  Vb = -2 * Va;
  If = (Vs - Va) / 4;
  P = 4 * If^2 + (Va - Vc)^2 / 8 + (Vb - Vc)^2 / 2 + Vc^2 / 8;
  printf('Va = %.6g V\n', Va);
  printf('Vb = %.6g V\n', Vb);
  printf('Vc = %.6g V\n', Vc);
  printf('I1 = %.6g A\n', I1);
  printf('Vo = %.6g V\n', Va - Vc);
  printf('P fuente = %.6g W\n', Vs * If);
  printf('P resistores = %.6g W\n', P);
  printf('P primario = %.6g W\n', Va * I1);
  printf('P secundario, entregada = %.6g W\n', Vb * (-I1 / 2));
end
