function ejemplo_1_1()
  % Ejemplo 1.1 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): la carga de 4600 electrones.
  % q = n e, con la carga del electrón redondeada como en el libro.
  % Respuesta del libro: q = -7.369e-16 C.
  e = -1.602e-19;   % carga del electrón, C (redondeada como en el libro)
  n = 4600;         % electrones
  printf('q = %.6g C\n', n * e);
end
