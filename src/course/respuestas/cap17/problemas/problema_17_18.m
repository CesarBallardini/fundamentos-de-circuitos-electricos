function problema_17_18()
  % Problema 17.18 (Alexander y Sadiku, 3.ª ed., sección 17.3): frecuencia fundamental y simetría de tres ondas.
  % w0 = 2 pi/T con T = 2, 3 y 4 s.

  printf('f1: ω0 = %s rad/s\n', texto(2 * pi / 2));
  printf('f1: simetría = %s\n', 'impar y de media onda (cuarto de onda impar)');
  printf('f2: ω0 = %s rad/s\n', texto(2 * pi / 3));
  printf('f2: simetría = %s\n', 'par (el pulso de 1 < t < 2 se repite en −2 < t < −1)');
  printf('f3: ω0 = %s rad/s\n', texto(2 * pi / 4));
  printf('f3: simetría = %s\n', 'par y de media onda (cuarto de onda par)');
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
