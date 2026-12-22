function problema_de_practica_1_2()
  % Problema de práctica 1.2 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): de una carga exponencial a la corriente.
  % i = dq/dt con q = 10 - 10 e^(-2t) mC, en t = 0.5 s.
  % Respuesta del libro: i = 7.36 mA.
  t = 0.5;                  % s
  i = 20 * exp(-2 * t);     % mA: dq/dt de q = 10 - 10 e^(-2t) mC
  printf('i(0.5 s) = %.6g mA\n', i);
end
