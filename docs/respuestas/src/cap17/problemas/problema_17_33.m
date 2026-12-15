function problema_17_33()
  % Problema 17.33 (Alexander y Sadiku, 3.ª ed., sección 17.4): 3 + (4/π)Σ sen(nπt)/n en 10 Ω y 2 H ∥ 1/4 F.
  % H(s) = 2s/(5s^2 + 2s + 10); w0 = pi.
  T = 2;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  c0 = 3;   % valor medio (cd)
  cn = @(n) -2j ./ (n * pi);   % coeficientes complejos (n >= 1)
  h = @(s) 2 * s ./ (5 * s.^2 + 2 * s + 10);   % vo/vs: 10 Ω en serie con 2 H ∥ 1/4 F
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  printf('vo(t) = %s V\n', '$\displaystyle\sum_{n=1}^{\infty}\dfrac{8\cos(n\pi t - \theta_n)}{\sqrt{(10 - 5n^2\pi^2)^2 + 4n^2\pi^2}}$, $\theta_n = 180^\circ - \tan^{-1}\dfrac{2n\pi}{5n^2\pi^2 - 10}$');
  printf('Vo1, Vo2, Vo3 = %s V\n', texto(limpio(2 * salida(1:3))));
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
