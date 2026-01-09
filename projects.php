<?php $content = include __DIR__ . '/data/content.php'; ?>
<?php $index = 'projects';
include('part-nav.php'); ?>
<section class="section section-swiper-absolute context-dark text-center wow fadeIn">
  <canvas class="waves" data-speed="5" data-wave-width="150%" data-animation="SineInOut"></canvas>
  <section class="breadcrumbs-custom bg-image context-dark"
    style="background-image: url(images/bg-breadcrumbs-01-1894x424.jpg);">
    <div class="container">
      <h3 class="breadcrumbs-custom-title"><?php echo htmlspecialchars($projects['page_title'] ?? 'Projects'); ?></h3>
    </div>
  </section>
</section>

<!-- Section Projects Introduction -->
<?php $projects = $content['projects']; ?>
<section class="section section-lg bg-default wow fadeIn">
  <div class="container">
    <div class="row justify-content-center text-center">
      <div class="col-lg-10">
        <h4 class="text-secondary"><?php echo htmlspecialchars($projects['title']); ?></h4>
        <p class="lead text-gray-700"><?php echo htmlspecialchars($projects['intro']); ?></p>
      </div>
    </div>
  </div>
</section>

<!-- Section Video Showcase -->
<section class="section section-lg bg-gray-100 wow fadeIn">
  <div class="container">
    <div class="row row-50">
      <?php foreach ($projects['videos'] as $video): ?>
        <div class="col-lg-4 col-md-6">
          <article class="project-card">
            <div class="project-card-video">
              <!-- YouTube Thumbnail avec bouton play -->
              <div class="youtube-thumbnail"
                style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                <a href="<?php echo htmlspecialchars($video['youtube_url']); ?>" target="_blank"
                  style="display: block; position: absolute; top: 0; left: 0; width: 100%; height: 100%;">
                  <img
                    src="https://img.youtube.com/vi/<?php echo htmlspecialchars($video['youtube_id']); ?>/hqdefault.jpg"
                    alt="<?php echo htmlspecialchars($video['title']); ?>"
                    style="width: 100%; height: 100%; object-fit: cover;"
                    onerror="this.src='images/bg-breadcrumbs-01-1894x424.jpg'" />
                  <!-- Play Button Overlay -->
                  <div
                    style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 68px; height: 48px; background: rgba(255,0,0,0.9); border-radius: 12px; transition: all 0.3s;">
                    <svg height="100%" version="1.1" viewBox="0 0 68 48" width="100%">
                      <path
                        d="M66.52,7.74c-0.78-2.93-2.49-5.41-5.42-6.19C55.79,.13,34,0,34,0S12.21,.13,6.9,1.55 C3.97,2.33,2.27,4.81,1.48,7.74C0.06,13.05,0,24,0,24s0.06,10.95,1.48,16.26c0.78,2.93,2.49,5.41,5.42,6.19 C12.21,47.87,34,48,34,48s21.79-0.13,27.1-1.55c2.93-0.78,4.64-3.26,5.42-6.19C67.94,34.95,68,24,68,24S67.94,13.05,66.52,7.74z"
                        fill="#f00"></path>
                      <path d="M 45,24 27,14 27,34" fill="#fff"></path>
                    </svg>
                  </div>
                </a>
              </div>
            </div>
            <div class="project-card-body mt-3">
              <div class="mb-2">
                <span class="badge badge-primary"><?php echo htmlspecialchars($video['category']); ?></span>
              </div>
              <h5 class="project-card-title"><?php echo htmlspecialchars($video['title']); ?></h5>
              <p class="text-gray-700"><?php echo htmlspecialchars($video['description']); ?></p>
              <a class="btn btn-outline-primary btn-sm mt-2" href="<?php echo htmlspecialchars($video['youtube_url']); ?>"
                target="_blank">
                <svg class="svg-icon-sm" role="img" style="width: 16px; height: 16px; margin-right: 4px;">
                  <use xlink:href="images/svg/sprite.svg#youtube"></use>
                </svg>
                Watch on YouTube
              </a>
            </div>
          </article>
        </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<!-- Section Call to Action -->
<section class="section section-lg bg-default wow fadeIn">
  <div class="container">
    <div class="row justify-content-center text-center">
      <div class="col-lg-8">
        <h4 class="text-secondary"><?php echo htmlspecialchars($projects['showcase_title']); ?></h4>
        <p class="text-gray-700"><?php echo htmlspecialchars($projects['showcase_text']); ?></p>
        <div class="mt-4">
          <a class="btn btn-primary btn-lg" href="<?php echo htmlspecialchars($projects['submit_link']); ?>">
            <?php echo htmlspecialchars($projects['submit_btn_text']); ?>
          </a>
          <a class="btn btn-outline-primary btn-lg ml-3"
            href="<?php echo htmlspecialchars($projects['channel_link']); ?>" target="_blank">
            <?php echo htmlspecialchars($projects['channel_btn_text']); ?>
          </a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- Section Project Categories -->
<section class="section section-lg bg-gray-100 wow fadeIn">
  <div class="container">
    <div class="row justify-content-center text-center mb-4">
      <div class="col-lg-10">
        <h4 class="text-secondary"><?php echo htmlspecialchars($projects['categories_title']); ?></h4>
        <p class="text-gray-700"><?php echo htmlspecialchars($projects['categories_intro']); ?></p>
      </div>
    </div>
    <div class="row row-40">
      <?php foreach ($projects['categories'] as $category): ?>
        <div class="col-md-4">
          <div class="card h-100 shadow-sm border-0">
            <div class="card-body text-center">
              <div class="mb-3">
                <svg class="svg-icon svg-icon-primary" role="img" style="width: 48px; height: 48px;">
                  <use xlink:href="images/svg/sprite.svg#<?php echo htmlspecialchars($category['icon']); ?>"></use>
                </svg>
              </div>
              <h5 class="card-title"><?php echo htmlspecialchars($category['title']); ?></h5>
              <p class="card-text text-gray-700"><?php echo htmlspecialchars($category['description']); ?></p>
            </div>
          </div>
        </div>
      <?php endforeach; ?>
    </div>
  </div>
</section>

<?php include('part-footer.php'); ?>
</div>
<div class="snackbars" id="form-output-global"></div>
<div class="block-with-svg-gradients">
  <svg xmlns="http://www.w3.org/2000/svg">
    <defs>
      <lineargradient id="svg-gradient-primary" x1="0%" y1="100%" x2="100%" y2="0%">
        <stop offset="0%" style="stop-color:rgb(104,89,163);stop-opacity:1"></stop>
        <stop offset="100%" style="stop-color:rgb(0,62,102);stop-opacity:1"></stop>
      </lineargradient>
    </defs>
  </svg>
</div>
<script src="js/core.min.js"></script>
<script src="js/script.js"></script>
</body>

</html>