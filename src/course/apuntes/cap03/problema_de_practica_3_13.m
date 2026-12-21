function problema_de_practica_3_13()
  % Problema de práctica 3.13 (Alexander y Sadiku, 3.ª ed., sección 3.9, p. 112): una carga en el colector.
  % LTK en el lazo de entrada, IC = β IB y LCK en el nodo del colector (figura 3.45).
  % Respuesta del libro: vo = 3 V, Io = 150 μA.
  beta = 80;
  IB = (1 - 0.7)/120e3;   % lazo de entrada, A
  IC = beta*IB;
  vo = (10 - 20e3*IC)/2;   % LCK en el colector
  Io = vo/20e3;
  printf('IB = %.6g μA\n', IB*1e6);
  printf('IC = %.6g μA\n', IC*1e6);
  printf('vo = %.6g V\n', vo);
  printf('Io = %.6g μA\n', Io*1e6);
end
