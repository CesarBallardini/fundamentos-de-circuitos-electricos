function problema_de_practica_14_9()
  % Problema de práctica 14.9 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 637): resonancia fuera de 1/√(LC).
  % Z = jω + 10/(1 + j2ω): Im Z = 0 cuando 1 + 4ω² = 20 (figura 14.29).
  % Respuesta del libro: 2.179 rad/s.
  omega0 = sqrt((20 - 1) / 4);
  z = 1j * omega0 + 10 / (1 + 2j * omega0);
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('Z en ω0 = %.6g Ω\n', real(z));
end
