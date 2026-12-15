function problema_1_3()
  % Problema 1.3 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga a partir de la corriente y de la carga inicial.
  % q(t) = q(0) + ∫ i dτ entre 0 y t.
  % Integrales hechas a mano: las respuestas son funciones del tiempo y se imprimen como texto (LaTeX).
  printf('a) q = %s C\n', '$3t+1$');
  printf('b) q = %s mC\n', '$t^2+5t$');
  printf('c) q = %s μC\n', '$2\sin(10t+\pi/6)+1$');
  printf('d) q = %s C\n', '$0.16-e^{-30t}\,(0.16\cos 40t+0.12\sin 40t)$');
end
