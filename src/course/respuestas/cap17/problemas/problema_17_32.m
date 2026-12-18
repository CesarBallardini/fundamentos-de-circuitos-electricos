function problema_17_32()
  % Problema 17.32 (Alexander y Sadiku, 3.ª ed., sección 17.4): corriente 1 + Σ cos(3nt)/n² en 1 Ω ∥ (2 Ω + 2 H).
  % Divisor de corriente por armónica: H(s) = 1/(3 + 2s), w0 = 3 rad/s.
  T = 2 * pi / 3;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  c0 = 1;   % valor medio (cd)
  cn = @(n) 1 ./ (2 * n.^2);   % coeficientes complejos (n >= 1)
  h = @(s) 1 ./ (3 + 2 * s);   % i/is: el divisor de corriente entre 1 Ω y la rama 2 Ω + 2 H
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  printf('i(t) = %s A\n', '$\dfrac13 + \displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(3nt - \tan^{-1}2n)}{3n^2\sqrt{1 + 4n^2}}$');
  printf('I1, I2, I3 = %s A\n', texto(limpio(2 * salida(1:3))));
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
