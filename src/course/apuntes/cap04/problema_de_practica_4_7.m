function problema_de_practica_4_7()
  % Problema de práctica 4.7 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 138): transformación con una fuente controlada.
  % 2ix con 5 Ω en serie pasa a 0.4ix con 5 Ω en paralelo; la LCK en el nodo t es 4 = ix + 10·ix/5 + 0.4·ix.
  % Respuesta del libro: ix = 1.176 A.
  ix = 4 / (1 + 10/5 + 2/5);
  printf('ix = %.6g A\n', ix);
  printf('v = %.6g V\n', 10 * ix);
end
