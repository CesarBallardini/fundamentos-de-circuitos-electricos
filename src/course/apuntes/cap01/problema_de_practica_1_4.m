function problema_de_practica_1_4()
  % Problema de práctica 1.4 (Alexander y Sadiku, 3.ª ed., sección 1.4, p. 12): la tensión a partir de la energía.
  % vab = w/q con w = -30 J, para a) q = 2 C y b) q = -6 C.
  % Respuesta del libro: a) -15 V, b) 5 V.
  w = -30;   % J, energía necesaria para llevar la carga de a a b
  printf('a) vab = %.6g V\n', w / 2);
  printf('b) vab = %.6g V\n', w / -6);
end
