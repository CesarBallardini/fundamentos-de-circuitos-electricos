function ejemplo_B_3()
  % Ejemplo B.3 (Alexander y Sadiku, 3.ª ed., sección B.2, pp. A-12 y A-13): operaciones con A = 2 + j5 y B = 4 - j6.
  % a) A*(A + B), con el conjugado A* = conj(A); b) (A + B)/(A - B).
  % Octave imprime con printf sólo la parte real de un complejo: se imprimen real() e imag() por separado.
  % Respuesta del libro: a) 7 - j32, b) -0.184 - j0.512.
  A = 2 + 5i;
  B = 4 - 6i;
  a = conj(A) * (A + B);
  b = (A + B) / (A - B);
  printf('a) parte real = %.6g\n', real(a));
  printf('a) parte imaginaria = %.6g\n', imag(a));
  printf('b) parte real = %.6g\n', real(b));
  printf('b) parte imaginaria = %.6g\n', imag(b));
end
