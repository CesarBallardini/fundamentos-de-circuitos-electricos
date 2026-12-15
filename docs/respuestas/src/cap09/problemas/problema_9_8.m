function problema_9_8()
  % Problema 9.8 (Alexander y Sadiku, 3.ª ed., sección 9.3): complejos en forma rectangular.
  % Producto y cociente de complejos; el resultado en forma rectangular con 4 cifras.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  a = fasor(15, 45) / (3 - 4j) + 2j;
  b = fasor(8, -20) / ((2 + 1j) * (3 - 4j)) + 10 / (-5 + 12j);
  c = 10 + fasor(8, 50) * (5 - 12j);
  printf('a) z = %s\n', rectangular(a));
  printf('b) z = %s\n', rectangular(b));
  printf('c) z = %s\n', rectangular(c));
end

function texto = rectangular(z)
  % Texto de un complejo en forma rectangular, con 4 cifras y el signo menos tipográfico: '−0.4243 + j4.97'.
  signos = '+-';
  texto = sprintf('%.4g %s j%.4g', real(z), signos((imag(z) < 0) + 1), abs(imag(z)));
  texto = strrep(texto, '-', '−');
end
