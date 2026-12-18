function problema_17_68()
  % Problema 17.68 (Alexander y Sadiku, 3.ª ed., sección 17.7): componentes de Fourier de la onda del problema 17.7.
  % Serie exacta del problema 17.7, en forma de seno y ángulo.
  T = 3;   % período [s]
  a0 = 1;   % valor medio (cd)
  an = @(n) 3 ./ (n * pi) .* sin(4 * n * pi / 3);   % coeficientes de cos nω0t
  bn = @(n) 3 ./ (n * pi) .* (1 - cos(4 * n * pi / 3));   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  c = cn(1:6);
  amplitudes = limpio(2 * abs(c));
  psi = limpio(mod(angle(c) * 180 / pi + 90 + 180, 360) - 180);   % ψn = φn + 90°
  psi(amplitudes == 0) = 0;   % sin amplitud, el ángulo no está definido
  printf('f0 = %s Hz\n', texto(1 / T));
  printf('cd = %s\n', texto(limpio(c0)));
  printf('A1…A6 = %s\n', texto(amplitudes));
  printf('ψ1…ψ6 = %s °\n', texto(psi));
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
