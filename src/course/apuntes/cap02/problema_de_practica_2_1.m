function problema_de_practica_2_1()
  % Problema de práctica 2.1 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): la corriente de un tostador.
  % Ley de Ohm, i = v/R, con R = 12 Ω y v = 110 V; potencia p = v i.
  % Respuesta del libro: i = 9.167 A.
  v = 110; r = 12;   % V, Ω
  i = v / r;
  printf('i = %.6g A\n', i);
  printf('p = %.6g W\n', v * i);
end
