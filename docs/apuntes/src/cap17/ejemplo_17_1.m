function ejemplo_17_1()
  % Ejemplo 17.1 (Alexander y Sadiku, 3.ª ed., sección 17.2, pp. 760–762): la onda cuadrada de 0 a 1 y Gibbs.
  % Coeficientes por integración numérica sobre 0 < t < 1; pico de Gibbs de la suma hasta n = 11 en t = 1/12.
  % Respuesta del libro: a0 = 1/2, an = 0, bn = 2/(n pi) para n impar.
  T = 2; w0 = 2 * pi / T;
  opciones = {'AbsTol', 1e-14, 'RelTol', 1e-12};   % integral() con más precisión que la de omisión
  a0 = integral(@(t) 1 + 0 * t, 0, 1, opciones{:}) / T;
  an = zeros(1, 5);
  bn = zeros(1, 5);
  for n = 1:5
    an(n) = 2 / T * integral(@(t) cos(n * w0 * t), 0, 1, opciones{:});
    bn(n) = 2 / T * integral(@(t) sin(n * w0 * t), 0, 1, opciones{:});
  end
  n = 1:2:11;   % suma hasta la armónica 11 (sólo hay impares)
  pico = 0.5 + sum(2 ./ (n * pi) .* sin(n * pi / 12));   % en t = 1/12 s
  printf('a0 = %s\n', texto(a0));
  printf('a1…a5 = %s\n', texto(limpio(an)));
  printf('b1…b5 = %s\n', texto(limpio(bn)));
  printf('φn (n impar) = %s °\n', texto(angle(an(1) - 1j * bn(1)) * 180 / pi));
  printf('suma hasta n = 11 en t = 1/12 s = %s\n', texto(pico));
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
