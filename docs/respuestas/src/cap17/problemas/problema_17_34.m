function problema_17_34()
  % Problema 17.34 (Alexander y Sadiku, 3.ª ed., sección 17.4): Σ 10/n² cos(nt + nπ/4) en un RLC serie, vo en C.
  % H(s) = 2/(s^2 + 2s + 2); w0 = 1.
  T = 2 * pi;   % período [s]
  w0 = 2 * pi / T;   % frecuencia fundamental [rad/s]
  c0 = 0;   % valor medio (cd)
  cn = @(n) 10 ./ n.^2 .* exp(1j * n * pi / 4) / 2;   % coeficientes complejos (n >= 1)
  h = @(s) 2 ./ (s.^2 + 2 * s + 2);   % vo/v: 2 Ω y 1 H en serie con 0.5 F; vo sobre el capacitor
  salida = @(n) h(1j * n * w0) .* cn(n);   % coeficientes de la salida
  cd_salida = 0;
  if c0 ~= 0
    cd_salida = real(c0 * h(0));   % cd de la salida, H(0) c0
  end
  printf('vo(t) = %s V\n', '$\displaystyle\sum_{n=1}^{\infty}\dfrac{20}{n^2\sqrt{n^4 + 4}}\cos\left(nt + \dfrac{n\pi}{4} - \theta_n\right)$, $\theta_n = \tan^{-1}\dfrac{2n}{2 - n^2}$ (en el cuadrante de $2 - n^2 + j2n$)');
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
