function ejemplo_B_4()
  % Ejemplo B.4 (Alexander y Sadiku, 3.ª ed., sección B.2, pp. A-13 y A-14): expresiones con formas mezcladas.
  % a) (2 + j5)(8e^{j10°}) / (2 + j4 + 2∠-40°), en polar; b) j(3 - j4)* / ((-1 + j6)(2 + j)^2), en rectangular.
  % Octave imprime con printf sólo la parte real de un complejo: se imprimen abs() y angle(), o real() e imag().
  % Respuesta del libro: a) 9.672∠40.66° (con más cifras, 9.671), b) 0.1622 - j0.027.
  a = (2 + 5i) * 8 * exp(1i * 10 * pi / 180) / (2 + 4i + 2 * exp(1i * (-40) * pi / 180));
  b = 1i * conj(3 - 4i) / ((-1 + 6i) * (2 + 1i)^2);
  printf('a) módulo = %.6g\n', abs(a));
  printf('a) ángulo = %.6g °\n', angle(a) * 180 / pi);
  printf('b) parte real = %.6g\n', real(b));
  printf('b) parte imaginaria = %.6g\n', imag(b));
end
