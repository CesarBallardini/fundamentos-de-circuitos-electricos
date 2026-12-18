function ejemplo_17_4()
  % Ejemplo 17.4 (Alexander y Sadiku, 3.ª ed., sección 17.3, p. 772): coseno rectificado de media onda, T = 4 s.
  % Par: a0 = (2/T) integral de f, an = (4/T) integral de f cos(n w0 t), de 0 a 1.
  % Respuesta del libro: a0 = 1/pi, a1 = 1/2, a2 = 0.2122, a4 = -0.0424.
  T = 4; w0 = 2 * pi / T;
  opciones = {'AbsTol', 1e-14, 'RelTol', 1e-12};   % integral() con más precisión que la de omisión
  a0 = 2 / T * integral(@(t) cos(pi * t / 2), 0, 1, opciones{:});
  an = zeros(1, 4);
  for n = 1:4
    an(n) = 4 / T * integral(@(t) cos(pi * t / 2) .* cos(n * w0 * t), 0, 1, opciones{:});
  end
  printf('a0 = %s\n', texto(a0));
  printf('a1…a4 = %s\n', texto(limpio(an)));
  printf('bn = %s\n', texto(0));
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
