function problema_de_practica_6_11()
  % Problema de práctica 6.11 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 232): inductancia de una escalera.
  % Figura 6.32: reducción desde el extremo derecho, en mH.
  % Respuesta del libro: 25 mH.
  paralelo = @(a, b) a * b / (a + b);
  L1 = paralelo(40 + 20, 30);   % mH
  L2 = paralelo(100 + L1, 40);  % mH
  Leq = paralelo(20 + L2, 50);  % mH
  printf('L1 = %.6g mH\n', L1);
  printf('L2 = %.6g mH\n', L2);
  printf('Leq = %.6g mH\n', Leq);
end
