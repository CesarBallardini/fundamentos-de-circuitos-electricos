function problema_de_practica_1_1()
  % Problema de práctica 1.1 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 8): la carga de dos millones de protones.
  % q = n |e|, con la carga elemental redondeada como en el libro.
  % Respuesta del libro: q = +3.204e-13 C.
  carga_proton = 1.602e-19;   % C (redondeada como en el libro)
  n = 2e6;                    % protones
  printf('q = %.6g C\n', n * carga_proton);
end
