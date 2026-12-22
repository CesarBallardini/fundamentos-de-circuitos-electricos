function problema_de_practica_1_8()
  % Problema de práctica 1.8 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 18): la potencia del haz de un tubo de imagen.
  % |i| = |e| dn/dt y p = V |i|, con |e| = 1.6e-19 C como en el libro.
  % Respuesta del libro: p = 48 mW.
  e = 1.6e-19;    % C, valor absoluto redondeado como en el libro
  dn_dt = 1e13;   % electrones por segundo
  v = 30e3;       % V
  i = e * dn_dt;  % A
  printf('|i| = %.6g μA\n', i * 1e6);
  printf('p = %.6g mW\n', v * i * 1e3);
end
