<?php $content = include __DIR__ . '/data/content.php'; ?>
<!-- Page Updated -->
<?php $index = 'events';
include('part-nav.php'); ?>
<section class="section section-swiper-absolute context-dark text-center wow fadeIn">
  <canvas class="waves" data-speed="5" data-wave-width="150%" data-animation="SineInOut"></canvas>
  <section class="breadcrumbs-custom bg-image context-dark"
    style="background-image: url(images/bg-breadcrumbs-01-1894x424.jpg);">
    <div class="container">
      <h3 class="breadcrumbs-custom-title">Events</h3>
    </div>
  </section>
</section>
<?php $event = $content['events']['featured']; ?>
<section class="section section-lg bg-default wow fadeIn">
  <div class="container">
    <div class="row row-40 align-items-center">
      <div class="col-lg-7">
        <h4 class="text-secondary"><?php echo htmlspecialchars($event['title']); ?></h4>
        <p class="lead text-gray-700"><?php echo htmlspecialchars($event['tagline']); ?></p>
        <ul class="list-inline list-inline-lg">
          <li class="list-inline-item">
            <div class="unit unit-sm align-items-center">
              <div class="unit-left">
                <svg class="svg-icon-sm svg-icon-primary" role="img">
                  <use xlink:href="images/svg/sprite.svg#small-calendar"></use>
                </svg>
              </div>
              <div class="unit-body"><?php echo htmlspecialchars($event['date_label']); ?></div>
            </div>
          </li>
          <li class="list-inline-item">
            <div class="unit unit-sm align-items-center">
              <div class="unit-left">
                <svg class="svg-icon-sm svg-icon-primary" role="img">
                  <use xlink:href="images/svg/sprite.svg#earth-globe"></use>
                </svg>
              </div>
              <div class="unit-body"><?php echo htmlspecialchars($event['location']); ?></div>
            </div>
          </li>
        </ul>
        <p class="text-gray-700"><?php echo htmlspecialchars($event['summary']); ?></p>
      </div>
      <div class="col-lg-5">
        <div class="card shadow-sm border-0 h-100">
          <div class="card-body">
            <h5 class="card-title">Highlights</h5>
            <ul class="list-marked">
              <?php foreach ($event['highlights'] as $item): ?>
                <li><?php echo htmlspecialchars($item); ?></li>
              <?php endforeach; ?>
            </ul>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section-lg bg-gray-100 wow fadeIn">
  <div class="container">
    <div class="row row-40">
      <div class="col-lg-6">
        <h4 class="text-secondary">Why attend?</h4>
        <ul class="list-marked">
          <?php if (!empty($event['why_attend'])): ?>
            <?php foreach ($event['why_attend'] as $item): ?>
              <li><?php echo htmlspecialchars($item); ?></li>
            <?php endforeach; ?>
          <?php endif; ?>
        </ul>
      </div>
      <div class="col-lg-6">
        <h4 class="text-secondary">Participation checklist</h4>
        <ol class="list-ordered">
          <?php if (!empty($event['participation_steps'])): ?>
            <?php foreach ($event['participation_steps'] as $step): ?>
              <li>
                <?php echo htmlspecialchars($step['text']); ?>
                <?php if (!empty($step['link']) && !empty($step['link_label'])): ?>
                  — <a href="<?php echo htmlspecialchars($step['link']); ?>"
                    target="_blank"><?php echo htmlspecialchars($step['link_label']); ?></a>
                <?php endif; ?>
              </li>
            <?php endforeach; ?>
          <?php endif; ?>
        </ol>

        <?php if (!empty($event['timeline'])): ?>
          <h4 class="text-secondary mt-4">Timeline</h4>
          <ul class="list-marked">
            <?php foreach ($event['timeline'] as $item): ?>
              <li><?php echo htmlspecialchars($item); ?></li>
            <?php endforeach; ?>
          </ul>
        <?php endif; ?>

        <h6 class="mt-4">Key contacts</h6>
        <ul class="list-unstyled">
          <?php if (!empty($event['contacts'])): ?>
            <?php foreach ($event['contacts'] as $contact): ?>
              <li><strong><?php echo htmlspecialchars($contact['label']); ?>:</strong>
                <?php echo htmlspecialchars($contact['value']); ?></li>
            <?php endforeach; ?>
          <?php endif; ?>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- Section CTA -->
<section class="section section-lg bg-default wow fadeIn">
  <div class="container">
    <div class="row justify-content-center text-center">
      <div class="col-lg-8">
        <h4 class="text-secondary">
          <?php echo htmlspecialchars($event['cta_title'] ?? 'Follow our Immersive Lab journey'); ?>
        </h4>
        <p class="text-gray-700"><?php echo htmlspecialchars($event['cta_text'] ?? ''); ?></p>
        <div class="mt-4">
          <a class="btn btn-primary btn-lg" href="<?php echo htmlspecialchars($event['cta_link'] ?? '#'); ?>"
            target="_blank">
            <svg class="svg-icon-sm" role="img" style="width: 24px; height: 24px; fill: white; margin-right: 8px;">
              <use xlink:href="images/svg/sprite.svg#youtube"></use>
            </svg>
            <?php echo htmlspecialchars($event['cta_btn_text'] ?? 'Visit our YouTube Channel'); ?>
          </a>
        </div>
      </div>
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