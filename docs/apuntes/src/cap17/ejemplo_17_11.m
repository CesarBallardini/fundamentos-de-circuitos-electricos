function ejemplo_17_11()
  % Ejemplo 17.11 (Alexander y Sadiku, 3.ª ed., sección 17.6, p. 785): serie exponencial del diente de sierra, T = 1 s.
  % cn = integral de t e^(-j 2 pi n t) de 0 a 1, con integral(); c(-n) = conj(cn).
  % Respuesta del libro: c0 = 1/2, cn = j/(2 n pi).
  opciones = {'AbsTol', 1e-14, 'RelTol', 1e-12};   % integral() con más precisión que la de omisión
  c = zeros(1, 4);
  for n = 0:3
    re = integral(@(t) t .* cos(2 * pi * n * t), 0, 1, opciones{:});
    im = -integral(@(t) t .* sin(2 * pi * n * t), 0, 1, opciones{:});
    c(n + 1) = complex(re, im);
  end
  c = limpio(c);
  printf('c0 = %s\n', texto(real(c(1))));
  printf('c1…c3 = %s\n', texto(c(2:4)));
  printf('θn (n > 0) = %s °\n', texto(limpio(angle(c(2)) * 180 / pi)));
  printf('θn (n < 0) = %s °\n', texto(limpio(angle(conj(c(2))) * 180 / pi)));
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
