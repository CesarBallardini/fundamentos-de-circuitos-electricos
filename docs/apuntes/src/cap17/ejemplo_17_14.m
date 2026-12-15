function ejemplo_17_14()
  % Ejemplo 17.14 (Alexander y Sadiku, 3.ª ed., sección 17.8, p. 795): el diente de sierra en un pasabajas ideal.
  % Pasan las armónicas con 2 pi n < 10 rad/s.
  % Respuesta del libro: y(t) = 1/2 - (1/pi) sen(2 pi t).
  w0 = 2 * pi; corte = 10;
  n = 1:9;
  pasan = n(n * w0 < corte);
  printf('armónica más alta que pasa = %s\n', texto(max(pasan)));
  printf('cd de la salida = %s\n', texto(0.5));
  printf('b1 de la salida = %s\n', texto(-1 / pi));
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
